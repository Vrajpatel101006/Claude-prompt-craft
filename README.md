# Claude Prompt Craft

**A practical prompt-engineering guide for Claude and Claude Code, with an opt-in `/prompt-refiner` skill.**

[![Quality checks](https://github.com/Vrajpatel101006/Claude-prompt-craft/actions/workflows/quality.yml/badge.svg)](https://github.com/Vrajpatel101006/Claude-prompt-craft/actions/workflows/quality.yml)

Claude Prompt Craft turns vague or incomplete instructions into clear, proportionate prompts. It aims to improve the result—not to make every prompt longer.

## See the difference

**Before**

```text
Make my app faster.
```

**After**

```text
Investigate the main performance bottlenecks in this repository. Inspect the relevant code and available profiling or logging evidence before proposing changes. Prioritize issues by measured impact, then recommend the smallest high-value fix. Do not invent benchmark results. If you make a change, run the relevant tests and compare performance before and after where a repeatable benchmark is available. Report what was measured and what remains uncertain.
```

The improved prompt makes the investigation evidence-based, asks for prioritization, and prevents made-up performance claims. It is longer because this task needs more context—not because every task does.

## When not to use Prompt Refiner

Do not add a refinement step when it makes the task slower or less clear:

- For a greeting or simple conversation.
- For a tiny factual request such as `What is 12 × 8?`.
- When your prompt already has a clear outcome, scope, and verification requirement.
- When you want Claude to perform the task immediately rather than return a prompt to copy.

For a task you want both refined and executed, invoke the skill and say **refine and run**.

## Contents

| Path | Description |
| --- | --- |
| [Prompt engineering guide](docs/PROMPT_ENGINEERING_GUIDE.md) | Core guide for Claude and Claude Code. |
| [How Claude Code works](docs/HOW_CLAUDE_CODE_WORKS.md) | Models, tools, context, and the agentic loop. |
| [Model-specific guidance](docs/MODEL_SPECIFIC_GUIDANCE.md) | How prompting changes across model generations. |
| [Failure cases](docs/FAILURE_CASES.md) | Examples where over-refinement makes things worse. |
| [Video inspirations](docs/VIDEO_NOTES.md) | Independent high-level lessons from the source talk. |
| [Prompt Refiner skill](.claude/skills/prompt-refiner/SKILL.md) | The installable skill definition. |
| [Skill framework](.claude/skills/prompt-refiner/references/PROMPT_FRAMEWORK.md) | Detailed task patterns and quality guardrails. |
| [Default workflow setup](docs/MAKE_PROMPT_REFINER_DEFAULT.md) | Optional always-on personal preference. |
| [Examples](examples/) | 11 before-and-after examples, including API and long-running tasks. |
| [Universal prompt template](templates/UNIVERSAL_PROMPT_TEMPLATE.md) | Copyable general-purpose structure. |
| [Structured evaluations](tests/prompt_refiner_cases.json) | Machine-readable regression cases. |
| [Suggested GitHub metadata](docs/REPOSITORY_METADATA.md) | Repository description and discovery topics to set in GitHub About. |

## Install

Clone this repository, then install the skill.

### Windows — global

```powershell
.\install-skill.ps1 -Global
```

### Windows — one project

```powershell
.\install-skill.ps1 -ProjectPath "C:\path\to\your-project"
```

### macOS / Linux — global

```bash
bash install-skill.sh --global
```

### macOS / Linux — one project

```bash
bash install-skill.sh --project /path/to/your-project
```

Both installers can be rerun safely and print the installation path. Restart or refresh Claude Code if the skill does not appear.

## Use

Invoke the skill when you need it:

```text
/prompt-refiner Build a login page for my application.
```

**Refine only** is the default: Claude returns a copy-ready prompt and does not execute the underlying task.

For execution, say:

```text
/prompt-refiner Refine and run: investigate and fix the failing tests in this repository.
```

The skill is intentionally **opt-in by default**. Its description targets requests to write or improve prompts, rather than every ordinary task. To enable always-on refinement as a personal preference, follow [this optional setup](docs/MAKE_PROMPT_REFINER_DEFAULT.md). That behavior is model-directed, so test it with your Claude Code version.

## Evaluations and CI

Validate the structured test cases and skill frontmatter without calling a model:

```bash
python scripts/run_prompt_evals.py --validate-only
python scripts/validate_repo.py
```

Run the actual cases through the Claude Code CLI:

```bash
python scripts/run_prompt_evals.py --live
```

Choose a model explicitly when comparing versions:

```bash
python scripts/run_prompt_evals.py --live --model <model-alias-or-id>
```

Live evaluations use your installed and authenticated Claude Code CLI, run in Plan mode, and may consume usage. CI runs static validation and Markdown link checks on pushes and pull requests. Live model evaluations are optional and can be started manually from GitHub Actions with the `ANTHROPIC_API_KEY` secret configured.

### Version tested

The repository does **not** claim compatibility with a pinned Claude Code CLI version yet. The maintainer has not completed a live CLI evaluation run against a recorded version. Check yours with:

```bash
claude --version
```

The live CI workflow prints the installed version in its logs. When reporting issues, include the exact CLI version and model ID.

## Design principles

1. Preserve the user's actual goal and constraints.
2. Match prompt detail to task complexity.
3. Ask Claude Code to inspect the real project rather than inventing its structure.
4. Add task-appropriate success criteria and verification.
5. Do not invent tools, facts, APIs, files, or permissions.
6. Keep destructive or external side effects approval-gated.
7. Keep tiny requests tiny.

## Sources

This project is inspired by [the original video](https://www.youtube.com/watch?v=XFYUKBPfUMw) and cross-checked against [Anthropic's prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [Claude Code documentation](https://code.claude.com/docs/en/overview), and the [Skills reference](https://code.claude.com/docs/en/skills). The video notes are independently paraphrased and do not reproduce a transcript.

## Contributing and releases

See [CONTRIBUTING.md](CONTRIBUTING.md), [CHANGELOG.md](CHANGELOG.md), and [RELEASING.md](RELEASING.md). GitHub Actions provides the tagged-release workflow; see the release guide. If the skill handles a prompt badly, use the [Prompt handled badly issue form](https://github.com/Vrajpatel101006/Claude-prompt-craft/issues/new?template=prompt-handled-badly.yml). Reports can become structured regression cases.

## License

MIT — see [LICENSE](LICENSE).
