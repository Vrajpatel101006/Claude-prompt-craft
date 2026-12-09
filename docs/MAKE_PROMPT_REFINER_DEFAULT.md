# Make Prompt Refiner your default workflow

The `/prompt-refiner` skill is designed to rewrite substantive task requests automatically when Claude Code decides the skill is relevant. Skill auto-invocation is model-directed, so it is not an unconditional software hook. To make the intended behavior explicit in every Claude Code project, add a short user-level instruction.

## Windows

Open or create:

```text
%USERPROFILE%\.claude\CLAUDE.md
```

Add:

```markdown
## Default prompt workflow

For every substantive task request, use the installed `prompt-refiner` skill first, even when I do not type `/prompt-refiner`.

By default, return the refined prompt in a copy-ready code block and do not execute the underlying task. Only execute when I explicitly ask you to refine and run, or separately authorize execution. Keep simple requests simple. I can opt out by asking you to skip prompt refinement.
```

Create the folder first if it does not exist. This is a user-level preference; do not add it to a shared project unless the whole team wants that behavior.

## macOS / Linux

Use:

```text
~/.claude/CLAUDE.md
```

Add the same instruction shown above.

## Important limitation

Claude Code skills are selected based on their descriptions and the current task; a skill is not a deterministic input filter. A user-level `CLAUDE.md` instruction makes your preference explicit, but the agent can still require direct invocation if auto-use is unavailable or disabled. You can always invoke it explicitly:

```text
/prompt-refiner [your rough request]
```

Official reference: [Claude Code skills](https://code.claude.com/docs/en/skills).
