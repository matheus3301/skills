# OMP worker procedure

## Prepare the run

- Inspect `omp --version` and the exact models available with `omp models find gpt-6.2-sol --json` and `omp models find gemini-4-hydrogen --json`. The bundled Python client matches OMP `19.2.1`, commit `b55cd1bb664d8ab46ddc77f2a34eb47555dbf1ac`. After an upgrade, verify model selection, settlement, and shutdown on a synthetic prompt before relying on the new combination. Python 3.11 or later runs the bundled client.
- Allocate each implementation worker its own Git worktree and branch from the agreed base. For example, run `git worktree add -b "$BRANCH" "$WORKTREE" "$BASE"` from the repository. Use a stable checkout for read-only investigations and reviews. RPC `cwd` selects the checkout. Git worktrees give isolated working trees with shared repository data.
- Use a private directory outside tracked project content. For example, run `umask 077` and `RUN=$(mktemp -d "${TMPDIR:-/tmp}/omp-run.XXXXXXXX")`. Keep a manifest of worker ID, owned paths and ref, worktree, provider/model, effort, session ID/path, and reviewed commit. Store prompts in files in that run directory. Keep raw transcripts and credentials out of deliverables and source control.
- Give the worker a bounded task, owned files, acceptance criteria, applicable repo instructions, test scope, and a checkpoint format. Specify any authorized publication actions. Keep delegation with the coordinator unless the task calls for nested workers. Preserve tool approvals and project trust. If a task needs interactive approval, use an appropriate UI-capable host. Project tests that use a knowledge collection should select a disposable fixture root explicitly.

## Dispatch and supervise

Set `OMP_SKILL` to this skill's directory. Launch this command in a persistent shell session with stdin kept open (for Codex `exec_command`, use `tty: true`). Retain the exec session ID for later writes and use one session per worker.

```sh
python3 -B "$OMP_SKILL/scripts/worker.py" \
  --cwd "$WORKTREE" --run-dir "$RUN/implementation" \
  --model openai-codex/gpt-6.2-sol --thinking high
```

For the Gemini worker, use its own worktree/run directory and pass `--model google/gemini-4-hydrogen --thinking medium`. The host uses the provider credentials that OMP already resolves. Configure `GEMINI_API_KEY` through OMP's supported credential setup. For no-cost runs, use an API key from a Gemini API Free Tier project with billing disabled. If a model is unavailable, check its exact provider, model, and error. Respect retry guidance and continue independent work. Report any requested lane that remains blocked.

Pass additional OMP flags with repeated `--omp-arg=FLAG` arguments. For example, `--omp-arg=--no-tools` suits a synthetic model probe. The host starts OMP in headless RPC mode and keeps the normal project instructions and tools available unless the caller restricts them.

Wait for a `ready` record before sending one JSON line with an absolute prompt-file path. Use fresh IDs for each command. The worker host supplies the file contents to RPC and keeps the model session alive for follow-ups.

```json
{"id":"initial","type":"prompt","file":"/absolute/private/run/assignment.md"}
{"id":"status-1","type":"status"}
{"id":"correction","type":"steer","file":"/absolute/private/run/correction.md"}
{"id":"recheck","type":"follow_up","file":"/absolute/private/run/recheck.md"}
{"id":"cancel","type":"abort"}
{"id":"finish","type":"stop"}
```

Send the commands that the assignment needs. A `status` record reports live streaming, compaction, queued work, and settlement. When work is streaming, send a correction using `steer` or schedule work with `follow_up`. When the session is settled, send a new `prompt`. A `steer` or `follow_up` acknowledgement confirms delivery to RPC, so check the resulting work before counting it as done. Commands acknowledged while a collector waits remain distinct from the correlated `prompt_result` for the original prompt.

In a `result` record, check `status`, `settled`, the model and effort, `fallback_applied`, and the private assistant-text file. Review any fallback event before attributing the result to the chosen model. Use the provider, model, and HTTP status to diagnose errors. If a receipt is lost or the host times out, check live status, the session, and the worktree before resending. For queued instructions, inspect the saved session or deliverables for later output. Treat text output as a checkpoint. Review the actual diff and run the relevant checks.

Use separate clients for concurrent workers. Serialize expensive builds or tests where CPU, memory, or ports are shared. Continue polling progress while productive work is underway. Keep execution, review, and integration under the coordinator. A worker's self-report never authorizes integration or publication.

## Resume and shut down

- Send `stop` when the worker's assignment is complete. For active work, send `abort` when cancellation is requested. The host withdraws pending inputs before stopping an unsettled session. Confirm a `stopped` record with `confirmed: true` and an empty `survivor_pids` list. Keep handoff artifacts as needed and inspect only the owned processes if cleanup is incomplete.
- To resume a persistent conversation, restart the same host command with `--resume SESSION_ID` and use the original worktree, run directory, model, and effort. The host requires the expected session ID. Use a fresh worktree or restore the intended ref when a later task needs a different base.
- If using the bundled SDK directly, OMP RPC uses line-delimited JSON with request IDs. The typed client negotiates the framing, correlates prompt outcomes, and reaps the child. Use one active prompt collector per client. Wait for `prompt_result` and then `wait_for_settled()` before handoff. EOF can drain accepted commands, so use explicit cancellation before closing the transport. OMP's nested `task` agents use their own model routing and the RPC protocol exposes observation and steering for them. For exact per-worker model and worktree control, use the directly owned RPC hosts in this procedure.

The two worker presets were verified on OMP `19.2.1` with distinct temporary sessions, explicit model and effort checks, completed synthetic prompts, settlement, and zero surviving worker PIDs. The bundled client is unmodified upstream source under its included MIT license. [Pinned RPC protocol](https://github.com/can1357/oh-my-pi/blob/b55cd1bb664d8ab46ddc77f2a34eb47555dbf1ac/docs/rpc.md) · [Pinned Python client](https://github.com/can1357/oh-my-pi/tree/b55cd1bb664d8ab46ddc77f2a34eb47555dbf1ac/sdk/python/omp-rpc)
