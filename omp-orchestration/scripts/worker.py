#!/usr/bin/env python3
"""Keep one OMP RPC worker alive and supervise it with JSON lines on stdin."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import fcntl
import json
import os
from pathlib import Path
import re
import signal
import sys
import threading

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent / "vendor"))
from omp_rpc import RpcClient


PROGRESS_EVENTS = {
    "agent_start", "tool_execution_start", "session_settled", "retry_fallback_applied"
}
OUTPUT_LOCK = threading.Lock()


def emit(kind, **fields):
    with OUTPUT_LOCK:
        print(json.dumps({"type": kind, **fields}), flush=True)


def session_snapshot(state):
    return {
        "session_id": state.session_id,
        "session_file": state.session_file,
        "provider": state.model.provider if state.model else None,
        "model": state.model.id if state.model else None,
        "thinking": state.thinking_level,
        "streaming": state.is_streaming,
        "compacting": state.is_compacting,
        "queued_messages": state.queued_message_count,
        "pending_async_work": state.has_pending_async_work,
        "settled": state.is_settled,
    }


def collect_prompt(client, command_id, message, run_dir, timeout):
    try:
        turn = client.prompt_and_wait(message, timeout=timeout)
        client.wait_for_settled(timeout=timeout)
        result = turn.result
        snapshot = session_snapshot(client.get_state())
        output = {
            "id": command_id,
            "status": result.status if result else "not_dispatched",
            "request_id": result.id if result else None,
            "fallback_applied": any(event.type == "retry_fallback_applied" for event in turn.events),
            **snapshot,
        }
        if result and result.error:
            error = result.error
            output["error"] = {
                "provider": error.provider,
                "model": error.model,
                "http_status": error.http_status,
                "retryable": error.retryable,
                "code": error.code,
            }
            retry = re.search(
                r"retry[- ]after[\s:=]+(\d+(?:\.\d+)?)\s*(ms|s)?", error.message, re.I
            )
            if retry and retry[2]:
                output["error"]["retry_after_seconds"] = float(retry[1]) / (
                    1000 if retry[2].lower() == "ms" else 1
                )
        if turn.assistant_text is not None:
            path = run_dir / f"{command_id}.assistant.md"
            with path.open("x", encoding="utf-8") as result_file:
                result_file.write(turn.assistant_text)
            output["assistant_file"] = str(path)
        emit("result", **output)
    except Exception as error:
        emit("result", id=command_id, status="host_error", error_type=type(error).__name__)


def serve(args, run_dir):
    provider, model = args.model.split("/", 1)
    sessions = run_dir / "sessions"
    sessions.mkdir(exist_ok=True)
    if not args.resume and any(sessions.iterdir()):
        raise ValueError("Existing worker sessions require --resume and the expected session ID.")

    client = RpcClient(
        executable="omp", cwd=args.cwd.resolve(strict=True), session_dir=sessions,
        model=args.model, thinking=args.thinking, no_ui=True, no_title=True,
        extra_args=("--no-prewalk", *args.omp_arg),
        startup_timeout=60, request_timeout=20, max_event_history=2048,
    )
    executor = ThreadPoolExecutor(max_workers=1)
    pending = None
    started = False
    command_ids = set()
    try:
        client.start()
        started = True
        if args.resume:
            opened = client.open_session(sessions, provider=provider, model_id=model)
            if opened.cancelled or not opened.resumed or opened.session_id != args.resume:
                raise ValueError("The expected saved session could not be resumed.")
        state = session_snapshot(client.get_state())
        actual = state["provider"], state["model"], state["thinking"]
        if actual != (provider, model, args.thinking):
            emit("selection_mismatch", expected_model=args.model, expected_thinking=args.thinking, **state)
            raise ValueError("Worker model or thinking level differs from the requested selection.")

        def progress(event):
            if event.type in PROGRESS_EVENTS:
                emit("event", name=event.type, tool=getattr(event, "tool_name", None))

        client.set_event_filter(sorted(PROGRESS_EVENTS | {"message_end"}))
        client.on_event(progress)
        emit("ready", **state)
        for line in sys.stdin:
            command_id = None
            try:
                command = json.loads(line)
                if not isinstance(command, dict):
                    raise ValueError("Expected a JSON command object.")
                command_id = command.get("id")
                if not isinstance(command_id, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", command_id):
                    command_id = None
                    raise ValueError("Supply an ID of up to 64 letters, digits, underscores, or hyphens.")
                if command_id in command_ids:
                    raise ValueError("This command ID has already been used.")
                command_ids.add(command_id)

                action = command.get("type")
                if action == "stop":
                    emit("ack", id=command_id, command=action)
                    break
                if action == "status":
                    emit("status", id=command_id, **session_snapshot(client.get_state()))
                    continue
                if action == "abort":
                    client.abort()
                elif action in ("prompt", "steer", "follow_up"):
                    prompt_file = Path(command["file"])
                    if not prompt_file.is_absolute():
                        raise ValueError("The prompt file path must be absolute.")
                    message = prompt_file.read_text(encoding="utf-8")
                    if not message.strip():
                        raise ValueError("The prompt file must contain a message.")
                    current = session_snapshot(client.get_state())
                    if action == "prompt":
                        if not current["settled"] or (pending and not pending.done()):
                            raise ValueError("The worker is active. Use steer or follow_up.")
                        selected = current["provider"], current["model"], current["thinking"]
                        if selected != (provider, model, args.thinking):
                            raise ValueError("Worker model or thinking level changed. Inspect status before assigning work.")
                        if (run_dir / f"{command_id}.assistant.md").exists():
                            raise ValueError("This prompt ID already has a saved result.")
                        emit("ack", id=command_id, command=action)
                        pending = executor.submit(collect_prompt, client, command_id, message, run_dir, args.timeout)
                        continue
                    if current["settled"]:
                        raise ValueError("The worker is settled. Use prompt to start the next turn.")
                    if action == "steer":
                        client.steer(message)
                    else:
                        client.follow_up(message)
                else:
                    raise ValueError("Unknown command type.")
                emit("ack", id=command_id, command=action)
            except ValueError as error:
                emit("rejected", id=command_id, reason=str(error))
            except Exception as error:
                emit("rejected", id=command_id, error_type=type(error).__name__)
    finally:
        if started:
            try:
                if not client.get_state().is_settled:
                    restored = client.abort_and_restore_queue()
                    emit("withdrawn", steering=len(restored.steering), follow_up=len(restored.follow_up))
                    client.wait_for_settled(timeout=15)
            except Exception as error:
                emit("shutdown_warning", error_type=type(error).__name__)
        confirmed = client.stop()
        executor.shutdown(wait=True)
        emit("stopped", confirmed=confirmed, survivor_pids=client.survivor_pids)
    return 0 if confirmed else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cwd", required=True, type=Path)
    parser.add_argument("--run-dir", required=True, type=Path)
    parser.add_argument("--model", default="openai-codex/gpt-6.2-sol")
    parser.add_argument("--thinking", default="high")
    parser.add_argument("--resume", metavar="SESSION_ID")
    parser.add_argument("--timeout", type=float, default=3600, metavar="SECONDS")
    parser.add_argument("--omp-arg", action="append", default=[], metavar="ARG")
    args = parser.parse_args()
    if not all(args.model.partition("/")[::2]):
        parser.error("--model must be provider/model-id")
    if args.timeout <= 0:
        parser.error("--timeout must be greater than zero")

    os.umask(0o077)
    run_dir = args.run_dir.resolve()
    run_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
    if run_dir.stat().st_mode & 0o077:
        parser.error("--run-dir must be private")
    try:
        with (run_dir / "host.lock").open("a", encoding="utf-8") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return serve(args, run_dir)
    except BlockingIOError:
        emit("fatal", reason="Another host owns this run directory.")
    except ValueError as error:
        emit("fatal", reason=str(error))
    except Exception as error:
        emit("fatal", error_type=type(error).__name__)
    except KeyboardInterrupt:
        return 130
    return 1


def interrupt(_signal, _frame):
    raise KeyboardInterrupt


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, interrupt)
    raise SystemExit(main())
