# Execution Policy

## Default Order

`rule/config -> script -> skill -> agent`

## Policy

- Prefer rule or config when the path is already known.
- Prefer a script when the task is deterministic and repeatable.
- Prefer a skill when the workflow is stable but still needs bounded judgment.
- Use an agent only when the target is clear but the path still needs dynamic planning.
