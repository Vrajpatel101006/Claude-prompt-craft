# Claude Prompt Craft

![Claude Prompt Craft logo](assets/brand/claude-prompt-craft-logo.svg)

**A practical prompt-engineering guide for Claude chat and Claude Code, with Prompt Refiner and App Discovery skills.**

[![Quality checks](https://github.com/Vrajpatel101006/Claude-prompt-craft/actions/workflows/quality.yml/badge.svg)](https://github.com/Vrajpatel101006/Claude-prompt-craft/actions/workflows/quality.yml)

Claude Prompt Craft includes two focused skills. Prompt Refiner improves prompts when explicitly invoked. App Discovery guides new website, web app, mobile app, and application requests through a one-time choice between guided discovery and a direct build. Both skills work in Claude chat and Claude Code; the repository builds separate chat-compatible ZIPs for each.

## Find Claude Prompt Craft in Claude's directory

Claude Prompt Craft is packaged as two separately searchable plugin listings. Both use the shared brand logo, with distinct names, descriptions, and discovery keywords:

- **App Discovery by Claude Prompt Craft** — turn a new app idea into a requirements-first brief and quality-focused build. [Plugin bundle](plugins/app-discovery/) · [Listing README](plugins/app-discovery/README.md)
- **Prompt Refiner by Claude Prompt Craft** — turn an explicitly requested prompt into clear, actionable instructions. [Plugin bundle](plugins/prompt-refiner/) · [Listing README](plugins/prompt-refiner/README.md)

Each plugin folder is designed for its own submission at the [Claude directory developer portal](https://claude.ai/directory/manage). See the [submission guide](docs/CLAUDE_DIRECTORY_SUBMISSION.md). Directory approval and publication are controlled by Anthropic; these repository files prepare the bundles but do not submit or publish them.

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
- When you only want the prompt text, say so (see below).

Once you invoke the skill, it refines your request and then does the task in the same reply. To get only the prompt and have nothing run, say **"give me the prompt"** (or **"prompt only"**).

## Contents

| Path | Description |
| --- | --- |
| [Prompt engineering guide](docs/PROMPT_ENGINEERING_GUIDE.md) | Core guide for Claude chat and Claude Code. |
| [How Claude Code works](docs/HOW_CLAUDE_CODE_WORKS.md) | Models, tools, context, and the agentic loop. |
| [Model-specific guidance](docs/MODEL_SPECIFIC_GUIDANCE.md) | How prompting changes across model generations. |
| [Failure cases](docs/FAILURE_CASES.md) | Examples where over-refinement makes things worse. |
| [Video inspirations](docs/VIDEO_NOTES.md) | Independent high-level lessons from the source talk. |
| [Prompt Refiner skill](.claude/skills/prompt-refiner/SKILL.md) | Manual-only prompt refinement skill. |
| [App Discovery skill](.claude/skills/app-discovery/SKILL.md) | Compact two-message new-app discovery, direct build, conditional research, and build-quality checks. |
| [App Discovery references](.claude/skills/app-discovery/references/) | Palette contrast, competitor research, and backend architecture resources. |
| [Skill framework](.claude/skills/prompt-refiner/references/PROMPT_FRAMEWORK.md) | Detailed task patterns and quality guardrails. |
| [Invocation settings](docs/MAKE_PROMPT_REFINER_DEFAULT.md) | How opt-in behavior differs across Claude surfaces. |
| [Claude chat smoke tests](tests/CLAUDE_CHAT_SMOKE_TESTS.md) | Manual activation and compatibility checks. |
| [Examples](examples/) | Before-and-after examples, including API and long-running tasks. |
| [Universal prompt template](templates/UNIVERSAL_PROMPT_TEMPLATE.md) | Copyable general-purpose structure. |
| [Structured evaluations](tests/prompt_refiner_cases.json) | Machine-readable regression cases. |
| [Security policy](SECURITY.md) | How to report a vulnerability privately. |
| [GitHub security settings](docs/SECURITY_SETTINGS.md) | Owner-only setup for access, branch rules, and security controls. |

## Install without cloning

You do not need repository access, a GitHub account with write access, or a local clone to install either skill. Download the two distribution assets from the public [GitHub Releases](https://github.com/Vrajpatel101006/Claude-prompt-craft/releases) page:

- `prompt-refiner-vX.Y.Z.zip` and `prompt-refiner-vX.Y.Z.zip.sha256`
- `app-discovery-vX.Y.Z.zip` and `app-discovery-vX.Y.Z.zip.sha256`

Replace `vX.Y.Z` with the version shown on the release page. Keep both files in the same folder, then verify the ZIP before installing it.

**macOS / Linux**

```bash
sha256sum -c prompt-refiner-vX.Y.Z.zip.sha256
sha256sum -c app-discovery-vX.Y.Z.zip.sha256
```

**Windows PowerShell**

```powershell
$files = @(
    @{ Zip = ".\prompt-refiner-vX.Y.Z.zip"; Checksum = ".\prompt-refiner-vX.Y.Z.zip.sha256" },
    @{ Zip = ".\app-discovery-vX.Y.Z.zip"; Checksum = ".\app-discovery-vX.Y.Z.zip.sha256" }
)
foreach ($file in $files) {
    $expected = (Get-Content $file.Checksum).Split()[0].ToLowerInvariant()
    $actual = (Get-FileHash $file.Zip -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $expected) { throw "SHA-256 checksum mismatch: $($file.Zip)" }
    "Checksum verified: $($file.Zip)"
}
```

### Install in Claude chat

1. Open Claude and go to **Settings → Capabilities → Skills** (the exact entry may depend on your plan and workspace settings).
2. Choose the option to upload a skill, then upload the verified ZIP or ZIPs.
3. Enable each skill you uploaded. Invoke Prompt Refiner explicitly, for example: `Use the Prompt Refiner skill to improve this prompt: build a portfolio website.` App Discovery is eligible for new-app build requests described below.

Skills availability and upload controls depend on the Claude plan and, for managed workspaces, administrator settings.

### Install in Claude Code

Extract each verified ZIP into your user-level skills directory. Each archive contains its own folder (`prompt-refiner/` or `app-discovery/`).

**macOS / Linux**

```bash
mkdir -p "$HOME/.claude/skills"
unzip -o prompt-refiner-vX.Y.Z.zip -d "$HOME/.claude/skills/"
unzip -o app-discovery-vX.Y.Z.zip -d "$HOME/.claude/skills/"
```

**Windows PowerShell**

```powershell
$skills = Join-Path $HOME ".claude\skills"
New-Item -ItemType Directory -Force -Path $skills | Out-Null
Expand-Archive -Path ".\prompt-refiner-vX.Y.Z.zip" -DestinationPath $skills -Force
Expand-Archive -Path ".\app-discovery-vX.Y.Z.zip" -DestinationPath $skills -Force
```

Then invoke `/prompt-refiner` in Claude Code. The skill is manual-only by default.

## Use with Claude chat (build from source)

Claude chat accepts custom Agent Skills as ZIP uploads. To build the same package from a local source checkout:

```bash
python scripts/package_skill.py
```

The script builds and validates both archives by default:

```text
dist/prompt-refiner.zip
dist/app-discovery.zip
```

The ZIP contains the skill folder and Markdown reference files only—no executable scripts. The packaging script removes Claude Code-only frontmatter fields because Claude chat accepts the standard Agent Skills fields. See the [manual Claude chat tests](tests/CLAUDE_CHAT_SMOKE_TESTS.md) after upload.

In Claude chat, once you invoke the skill it refines your request and performs the task (as far as the available tools and your authorization allow). Say **"give me the prompt"** or **"prompt only"** to receive just the prompt without running anything. The skill still starts only when you ask for it. Skill selection is model-directed, so verify activation with the smoke tests.

## Use with Claude Code (source checkout)

Clone the repository, open it as your project, or install the skill into your user profile.

### Windows — global

```powershell
.\install-skill.ps1 -Global  # both skills
.\install-skill.ps1 -Global -Skill app-discovery
```

### Windows — one project

```powershell
.\install-skill.ps1 -ProjectPath "C:\path\to\your-project"  # both skills
.\install-skill.ps1 -ProjectPath "C:\path\to\your-project" -Skill prompt-refiner
```

### macOS / Linux — global

```bash
bash install-skill.sh --global  # both skills
bash install-skill.sh --global --skill app-discovery
```

### macOS / Linux — one project

```bash
bash install-skill.sh --project /path/to/your-project  # both skills
bash install-skill.sh --project /path/to/your-project --skill prompt-refiner
```

Both installers install both skills by default. Add `--skill app-discovery` or `--skill prompt-refiner` (PowerShell: `-Skill`) to install only one. They can be rerun safely and print each installation path.

**Claude Code invocation is manual-only by default.** The Claude Code copy sets `disable-model-invocation: true`, so Claude will not select the skill on its own. Invoke it when needed:

```text
/prompt-refiner Build a login page for my application.
```

**Refine and run** is the default once you invoke the skill: Claude refines your request internally and then does the task.

An ordinary invoked request runs by default, for example:

```text
/prompt-refiner Investigate and fix the failing tests in this repository.
```

If you enabled the skill in your Claude account, Claude Code v2.1.273 or later can also sync enabled skills when signed in with the same Claude account. Account-synced skills do not sync when Claude Code is authenticated with an API key; use the local installer in that case. See the [Claude skill setup documentation](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## App Discovery

App Discovery is for creating a **new** website, web app, mobile app, or application. It does not trigger for existing-project fixes, build/CI/compile errors, prompt-only requests, questions or explanations, code reviews, or tiny scripts. It asks once per conversation; a new conversation resets the choice.

The normal guided path uses two fixed-template messages. Message 1 gathers requirements first: app type/platform, audience and goal, real-users vs personal, visual direction, key screens, and stack/skill/budget. Message 2 is one proposal covering palettes, a design system, screens, core/optional features, stack, backend, responsive and motion behavior, testable acceptance criteria, creative defaults, risk/confidence, and conditional competitor research. Message 2 is capped at 400 words, or 500 with its competitor table or in quality mode. Saying “don't worry about tokens” or “best result” turns on quality mode: no token-saver question, a fuller proposal, and a first-pass build against every acceptance item and references/DESIGN_BAR.md. Only an exact standalone reply **build** to Message 1 skips planning; “Build me a portfolio website” does not. Message 1 is asked at most once per conversation. Reply **ok** to build, or edit by number. Ambiguous free-text edits get at most two confirmation lists of eight lines. **stop** or **just build it** ends planning: every open slot takes its recommended default and the build starts with no further round.

On a user's own machine in Claude Code or another local agent, the optional token-saver block is appended after Message 2, once requirements are gathered, and never in quality mode. It is never shown in claude.ai chat or a hosted sandbox, and nothing is installed automatically. References load only when their subject is needed. The build contract preserves confirmed decisions and requires honest verification.
## Evaluations and CI

Validate both skills' frontmatter and eval definitions, local Markdown links, and both Claude chat ZIPs without calling a model:

```bash
python scripts/run_prompt_evals.py --validate-only
python scripts/run_prompt_evals.py --self-test
python scripts/test_installers.py
python scripts/validate_repo.py
python scripts/package_skill.py
python scripts/measure_tokens.py --baseline <main-baseline-sha>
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

## Repository access and contribution policy

The repository is public so people can read the guide and download release assets. **Installing or using Prompt Refiner does not require repository access.**

Write access is reserved for the repository owner and collaborators the owner explicitly trusts. Outside contributors should use forks and pull requests; they do not need collaborator access. Every change to `.claude/skills/prompt-refiner/` requires review and approval by the owner before it is merged. The [CODEOWNERS file](.github/CODEOWNERS) assigns the owner to the entire repository and explicitly to the workflows, scripts, and skill directory.

GitHub enforces required pull-request and Code Owner reviews only after the owner activates the corresponding branch ruleset. The current settings must be checked by the owner using the [security settings guide](docs/SECURITY_SETTINGS.md); the presence of CODEOWNERS alone does not block direct pushes. GitHub does not let a pull-request author approve their own PR. For a skill change authored by the owner, the owner must still inspect and accept the diff personally; GitHub cannot record that as a self-approval. Use a deliberately limited owner bypass only after that review, or arrange an independent trusted review and understand how that reviewer is configured as a Code Owner.

## Security and maintenance

- Read [SECURITY.md](SECURITY.md) before reporting a vulnerability.
- Repository-owner settings such as private vulnerability reporting, secret scanning, push protection, Dependabot alerts, workflow permissions, branch rules, and tag rules are documented in [GitHub security settings](docs/SECURITY_SETTINGS.md); adding files cannot enable these settings.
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
