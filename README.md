# shareAI-workspace

A lightweight file-based shared context workspace for main agents and sub-agents.

This project packages a reusable `task/` workspace pattern as a standalone skill and template kit so teams can share task context across multiple agents without publishing their private project repository.

## What It Solves

- Sub-agents cannot reliably share runtime context.
- Long tasks lose state across turns, days, or handoffs.
- Decisions, blockers, and current task scope drift into chat history and become hard to reuse.
- Teams want a lightweight collaboration layer instead of a heavy workflow system.

## What Is Included

- A publishable skill: `skill/shared-task-workspace/`
- A reusable `task/` workspace skeleton under `assets/task/`
- Lightweight role definitions for a main agent, a design expert, and an implementation expert
- Templates for current task, progress, decisions, and sub-agent reports
- A small routing script for choosing `rule/config -> script -> skill -> agent`
- A simple install script for copying the workspace into another repository

## How To Use

### Option 1: Use as a skill

Copy `skill/shared-task-workspace/` into your local Codex skills directory.

### Option 2: Use as a project template

Run:

```bash
python skill/shared-task-workspace/scripts/install_task_workspace.py --target /path/to/your/repo
```

This copies the `task/` workspace into the target repository.

## Relationship To LMOP

This repository contains the reusable pattern only.
LMOP can keep its own local implementation and custom role definitions while selectively syncing improvements from this standalone project.
