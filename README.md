# Claude Prompt Craft

**A practical prompt-engineering guide for Claude chat and Claude Code, with one reusable Prompt Refiner skill.**

[![Quality checks](https://github.com/Vrajpatel101006/Claude-prompt-craft/actions/workflows/quality.yml/badge.svg)](https://github.com/Vrajpatel101006/Claude-prompt-craft/actions/workflows/quality.yml)

Claude Prompt Craft turns vague or incomplete instructions into clear, proportionate prompts. It aims to improve the result—not to make every prompt longer. The same core skill instructions work in Claude chat and Claude Code; the repository builds a chat-compatible ZIP separately from the Claude Code version.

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

For a task you want both refined and executed, explicitly say **refine and run**.

## Contents

| Path | Description |
| --- | --- |
| [Prompt engineering guide](docs/PROMPT_ENGINEERING_GUIDE.md) | Core guide for Claude chat and Claude Code. |
| [How Claude Code works](docs/HOW_CLAUDE_CODE_WORKS.md) | Models, tools, context, and the agentic loop. |
| [Model-specific guidance](docs/MODEL_SPECIFIC_GUIDANCE.md) | How prompting changes across model generations. |
| [Failure cases](docs/FAILURE_CASES.md) | Examples where over-refinement makes things worse. |
| [Video inspirations](docs/VIDEO_NOTES.md) | Independent high-level lessons from the source talk. |
| [Prompt Refiner skill](.claude/skills/prompt-refiner/SKILL.md) | Shared skill source and Claude Code invocation controls. |
| [Skill framework](.claude/skills/prompt-refiner/references/PROMPT_FRAMEWORK.md) | Detailed task patterns and quality guardrails. |
| [Invocation settings](docs/MAKE_PROMPT_REFINER_DEFAULT.md) | How opt-in behavior differs across Claude surfaces. |
| [Claude chat smoke tests](tests/CLAUDE_CHAT_SMOKE_TESTS.md) | Manual activation and compatibility checks. |
| [Examples](examples/) | Before-and-after examples, including API and long-running tasks. |
| [Universal prompt template](templates/UNIVERSAL_PROMPT_TEMPLATE.md) | Copyable general-purpose structure. |
| [Structured evaluations](tests/prompt_refiner_cases.json) | Machine-readable regression cases. |
| [Security policy](SECURITY.md) | How to report a vulnerability privately. |
| [GitHub security settings](docs/SECURITY_SETTINGS.md) | Owner-only setup for secret protection and branch rules. |

## Use with Claude chat

Claude chat accepts custom Agent Skills as ZIP uploads. Build the ZIP from this repository:

```bash
python scripts/package_skill.py
```

The validated archive is created at:

```text
dist/prompt-refiner.zip
```

Then:

1. In Claude, enable **Code execution and file creation** (or **Create and edit files**) under **Settings → Capabilities**. Team and Enterprise users may need an administrator to enable Skills.
2. Open **Customize → Skills → Create skill → Upload a skill**, or use **Plugins → Add → Upload plugin** if that is the current interface.
3. Upload `dist/prompt-refiner.zip` and enable the Prompt Refiner skill.
4. Ask explicitly, for example: `Use the Prompt Refiner skill to improve this prompt: build a portfolio website.`

The ZIP contains the skill folder and Markdown reference files only—no executable scripts. The packaging script removes Claude Code-only frontmatter fields because Claude chat accepts the standard Agent Skills fields. See the [manual Claude chat tests](tests/CLAUDE_CHAT_SMOKE_TESTS.md) after upload.

In Claude chat, the skill returns a prompt by default; it does not execute the task unless you explicitly request **refine and run** and the required tools are available. Skill selection is model-directed, so verify activation with the smoke tests.

## Use with Claude Code

Clone the repository, open it as your project, or install the skill into your user profile.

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

The installers copy only the skill folder. They can be rerun safely and print the installation path.

**Claude Code invocation is manual-only by default.** The Claude Code copy sets `disable-model-invocation: true`, so Claude will not select the skill on its own. Invoke it when needed:

```text
/prompt-refiner Build a login page for my application.
```

**Refine only** is the default: Claude returns a copy-ready prompt and does not execute the underlying task.

For execution, say:

```text
/prompt-refiner Refine and run: investigate and fix the failing tests in this repository.
```

If you enabled the skill in your Claude account, Claude Code v2.1.273 or later can also sync enabled skills when signed in with the same Claude account. Account-synced skills do not sync when Claude Code is authenticated with an API key; use the local installer in that case. See the [Claude skill setup documentation](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## Evaluations and CI

Validate evaluation definitions, Claude Code frontmatter, local Markdown links, and the Claude chat ZIP without calling a model:

```bash
python scripts/run_prompt_evals.py --validate-only
python scripts/validate_repo.py
python scripts/package_skill.py
```

Run the actual prompt cases through an installed and authenticated Claude Code CLI:

```bash
python scripts/run_prompt_evals.py --live
```

Choose a model explicitly when comparing versions:

```bash
python scripts/run_prompt_evals.py --live --model <model-alias-or-id>
```

CI runs static validation and Markdown link checks on pushes and pull requests. Live model evaluations are optional and can be started manually from GitHub Actions by dispatching the workflow from `main`, with the `ANTHROPIC_API_KEY` secret configured. The workflow refuses live evaluation runs dispatched from other branches. The CLI installation uses an exact npm package version, and the API key is provided only to the key-check and evaluation steps—not to the installation step. Live evaluations do not run on pull requests.

### Version and test status

The optional live CI workflow pins Claude Code CLI `2.1.337` (the npm package's `latest` dist-tag when this was reviewed) and prints the installed version in its logs. Version `2.1.340` exists, but npm currently labels it `next` rather than `latest`; the workflow stays on the stable `latest` channel unless the pin is deliberately changed. The maintainer has not yet recorded a successful live-evaluation run against the pinned version. A passing static CI run does not mean the model evaluations passed. For bug reports, include the exact Claude Code version, model ID, and whether you tested in Claude chat or Claude Code.

## Security and maintenance

- Read [SECURITY.md](SECURITY.md) before reporting a vulnerability.
- Repository-owner settings such as private vulnerability reporting, secret push protection, and branch rules are documented in [GitHub security settings](docs/SECURITY_SETTINGS.md); adding files cannot enable these settings.
- GitHub Actions are pinned to full commit SHAs. Dependabot checks the pinned action references weekly.
- The skill does not pre-authorize tools. It instructs Claude to respect the permissions and safeguards already configured for the session.
- GitHub agent safety policy: agents open PRs only and never merge; the owner reviews **Files changed** before merging, with extra scrutiny for `.github/`, `scripts/`, and `.claude/skills/`.
- Agents must not access unrelated personal GitHub data or repository administration settings. Use least-privilege, repository-scoped permissions; prompt rules alone cannot technically restrict an over-privileged token or connector.

## Design principles

1. Preserve the user's actual goal and constraints.
2. Match prompt detail to task complexity.
3. Ask Claude Code to inspect the real project rather than inventing its structure.
4. Use only supplied files and actually available tools in Claude chat.
5. Add task-appropriate success criteria and verification.
6. Keep destructive or external side effects approval-gated.
7. Keep tiny requests tiny.

## Sources

This project is inspired by [the original video](https://www.youtube.com/watch?v=XFYUKBPfUMw) and cross-checked against [Anthropic's prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [Claude Code documentation](https://code.claude.com/docs/en/overview), the [Skills reference](https://code.claude.com/docs/en/skills), and the [Claude Help Center guide to Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude). Video notes are independently paraphrased and do not reproduce a transcript.

## Contributing and releases

See [CONTRIBUTING.md](CONTRIBUTING.md), [CHANGELOG.md](CHANGELOG.md), and [RELEASING.md](RELEASING.md). GitHub Actions provides a restricted tagged-release workflow. If the skill handles a prompt badly, use the [Prompt handled badly issue form](https://github.com/Vrajpatel101006/Claude-prompt-craft/issues/new?template=prompt-handled-badly.yml). Reports can become structured regression cases.

## License

MIT — see [LICENSE](LICENSE).
