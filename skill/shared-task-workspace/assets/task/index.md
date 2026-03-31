# Task Workspace

`task/` is the shared context layer for the main agent and any sub-agents.
Use it to keep the current task, key decisions, and current progress aligned.

## Minimal Use Rule

Update `task/` only at key points:

- a new task starts
- requirements or design change
- a sub-agent is used
- coding is about to start after design work
- a blocker, risk, or decision is confirmed

Do not write documents for every small action.

## Default Execution Order

`rule/config -> script -> skill -> agent`

Use a sub-agent only when simpler paths are not enough.

## What To Read

Main agent default:

1. `task/execution-policy.md`
2. `task/current-task.md`
3. `task/decisions.md`
4. `task/progress.md`

Read `task/goal.md` and `task/architecture.md` only when broader project context is needed.

Sub-agent default:

1. `task/current-task.md`
2. `task/decisions.md`
3. `task/progress.md`
