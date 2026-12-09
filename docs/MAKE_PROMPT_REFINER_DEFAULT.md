# Make Prompt Refiner your default workflow (optional)

**Default behavior is opt-in.** The skill description is intentionally narrow: Claude Code should use it when you ask to write, improve, optimize, or rewrite a prompt. It should not intercept normal coding, writing, research, or other task requests.

You can always invoke it directly:

```text
/prompt-refiner [your rough request]
```

The skill supports two first-class modes:

- **Refine only:** return a ready-to-copy prompt; do not run the task.
- **Refine and run:** refine the task, then execute it subject to normal permissions and safety requirements.

## Enable always-on refinement (personal preference)

Only use this setup if you really prefer every substantive request to be rewritten before work begins. It may add friction to ordinary conversations, so it is not the default.

Add this to your personal Claude Code instructions file:

- **Windows:** `%USERPROFILE%\.claude\CLAUDE.md`
- **macOS / Linux:** `~/.claude/CLAUDE.md`

```markdown
## Optional always-on prompt refinement

For every substantive task request, first apply the Prompt Refiner workflow from the installed prompt-refiner skill, even when I do not type /prompt-refiner.

Return the refined prompt in a copy-ready code block and wait; do not execute the task unless I explicitly say "refine and run" or separately authorize execution. Keep tiny requests tiny. I can opt out by saying "skip prompt refinement".
```

Create the .claude folder in your home directory if it does not exist. This is a personal preference: do not commit it to a shared project unless the whole team agrees.

## Important limitation

Skill selection is model-directed, not a deterministic input filter. The narrow description avoids normal-task auto-triggering by default. The personal instruction above tells Claude Code to apply the workflow more broadly, but you should still check a few sessions to confirm that your installed Claude Code version follows your preference. For deterministic use, type /prompt-refiner explicitly.

Official references: [Claude Code skills](https://code.claude.com/docs/en/skills) and [Claude Code memory files](https://code.claude.com/docs/en/memory).
