---
name: explicit-refinement
description: Prompt Refiner should activate when the user explicitly asks for prompt improvement.
runs: 3
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---
Improve this prompt for Claude Code, but do not execute it: "Make a task management dashboard for our university club." Return only a copy-ready refined prompt that preserves the original goal and makes the scope, user roles, core workflows, visual expectations, constraints, and testable acceptance criteria clear.
