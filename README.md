# Claude Prompt Craft

A practical prompt-engineering guide for Claude and Claude Code, with a reusable `/prompt-refiner` skill.

**Core idea:** make prompts clearer, not simply longer. Preserve the user's intent, provide relevant context, define useful constraints, and make success verifiable.

## Contents

- [Prompt engineering guide](docs/PROMPT_ENGINEERING_GUIDE.md)
- [How Claude Code works](docs/HOW_CLAUDE_CODE_WORKS.md)
- [Video study notes](docs/VIDEO_NOTES.md)
- [Prompt Refiner skill](.claude/skills/prompt-refiner/SKILL.md)
- [Prompt Refiner framework](.claude/skills/prompt-refiner/references/PROMPT_FRAMEWORK.md)
- [How to make it your default workflow](docs/MAKE_PROMPT_REFINER_DEFAULT.md)
- [Eight before-and-after examples](examples/)
- [Universal prompt template](templates/UNIVERSAL_PROMPT_TEMPLATE.md)
- [Skill evaluation cases](tests/PROMPT_REFINER_EVALS.md)

## Install

### Windows — global installation

From this repository folder, run:

```powershell
.\install-skill.ps1 -Global
```

### Windows — one project

```powershell
.\install-skill.ps1 -ProjectPath "C:\path\to\your-project"
```

### macOS / Linux — global installation

```bash
mkdir -p ~/.claude/skills/prompt-refiner
cp -R .claude/skills/prompt-refiner/. ~/.claude/skills/prompt-refiner/
```

Restart or refresh Claude Code if the skill does not appear. See the official [Claude Code Skills documentation](https://code.claude.com/docs/en/skills).

## Use

Invoke it directly:

```text
/prompt-refiner Build a login page for my application.
```

By default, the skill returns a refined prompt in a copy-ready block; it does not execute the underlying task unless you explicitly ask it to refine and run.

To make prompt refinement your default for substantive requests across projects, follow [Make Prompt Refiner your default workflow](docs/MAKE_PROMPT_REFINER_DEFAULT.md). Skill auto-invocation is model-directed rather than a deterministic input filter, so the guide also provides an explicit user-level `CLAUDE.md` instruction.

## Design principles

1. Preserve the user's actual goal and constraints.
2. Match prompt detail to task complexity.
3. Ask Claude Code to inspect the real project rather than inventing its structure.
4. Add task-appropriate success criteria and verification.
5. Do not invent tools, facts, APIs, files, or permissions.
6. Keep destructive or external side effects approval-gated.
7. Keep tiny requests tiny.

## Sources

This project is inspired by [the linked video](https://www.youtube.com/watch?v=XFYUKBPfUMw) and cross-checked against Anthropic's documentation:

- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices)

Video notes are paraphrased, not a reproduction of the transcript. Product behavior may change; consult current official docs.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Add regression cases when you find a prompt the skill handles poorly.

## License

MIT — see [LICENSE](LICENSE).
