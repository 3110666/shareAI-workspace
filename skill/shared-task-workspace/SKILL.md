---
name: shared-task-workspace
description: Set up a lightweight file-based shared context system for a main agent and sub-agents, including task, decisions, progress, role handoff, and execution-order guidance.
---

# Shared Task Workspace

Use this skill when a team wants to solve sub-agent context fragmentation by keeping shared task state on the filesystem instead of relying on runtime memory.

## What This Skill Provides

- A reusable `task/` workspace skeleton under `assets/task/`
- Lightweight role definitions for a main agent, a design expert, and an implementation expert
- Templates for current task, progress, decisions, and report handoff
- A lightweight execution policy: `rule/config -> script -> skill -> agent`
- An install script for copying the workspace into another repository

## When To Use It

Use this skill when:

- multiple agents need a shared source of truth
- tasks span multiple turns or days
- decisions and blockers need to survive handoffs
- the team wants a lightweight collaboration layer instead of a heavy process

## Installation

Use `scripts/install_task_workspace.py` to copy `assets/task/` into a target repository.
