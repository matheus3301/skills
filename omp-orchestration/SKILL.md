---
name: omp-orchestration
description: Dispatch and supervise Oh My Pi (OMP) workers from Codex when the user asks to use OMP for a task, including parallel implementation, investigation, and review. Handles persistent RPC sessions, worker model selection, worktree isolation, steering, and teardown.
---

# OMP Orchestration

When the user asks to use OMP for a task, start and supervise the OMP workers in the same turn. Use the requested worker count, models, and roles. If unspecified, choose the smallest useful group and use GPT-6.2 Sol for implementation. Assign Gemini 4 Hydrogen to exploration, independent review, or scoped implementation when the task data can be sent to Google.

| Default worker | Model selector | Thinking |
| --- | --- | --- |
| Sol | `openai-codex/gpt-6.2-sol` | `high` |
| Gemini | `google/gemini-4-hydrogen` | `medium` |

1. Read [the bundled worker procedure](references/worker-procedure.md). Inspect the repository and its instructions, choose an explicit base, and assign each writing worker an owned worktree and non-overlapping paths. Keep per-worker prompts, sessions, and results in a private run directory.
2. Start one [RPC worker host](scripts/worker.py) per assignment in an exec session with stdin kept open. Verify each worker's reported model, effort, and session identity. Send the scoped prompt and supervise the workers while reviewing the actual repository state.
3. Correct active work with `steer` and queue later instructions with `follow_up`. Check the correlated prompt outcome and wait for settlement before collecting changes. Validate diffs and tests, integrate within the user's scope, and stop the owned workers. Confirm teardown and report what was delivered.

Use local OMP authentication. Gemini uses the existing Gemini API Free Tier setup. Respect quota errors and keep billing disabled. Model choice and worktree ownership stay with the coordinator. Use a fresh session to move work to another provider and give it only approved context.
