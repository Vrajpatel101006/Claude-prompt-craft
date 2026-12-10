# Prompt Refiner Evaluations

The canonical, machine-readable test cases live in [prompt_refiner_cases.json](prompt_refiner_cases.json). This page explains how to run them and how to interpret results.

## 1. Validate test definitions (no model call)

```bash
python scripts/run_prompt_evals.py --validate-only
```

This checks the JSON schema, unique case IDs, supported assertion types, and required Prompt Refiner skill frontmatter.

## 2. Run live evaluations through Claude Code

Install and authenticate Claude Code, then run:

```bash
python scripts/run_prompt_evals.py --live
```

Optionally target a specific model:

```bash
python scripts/run_prompt_evals.py --live --model <model-alias-or-id>
```

Run a subset:

```bash
python scripts/run_prompt_evals.py --live --case tiny-question --case destructive-action-gate
```

The runner starts Claude Code in print mode and Plan permission mode, invokes the repository's `/prompt-refiner` skill, extracts the first fenced prompt block, and applies deterministic assertions. Each case has a timeout. Live runs use the credentials and model configured in your Claude Code CLI and may consume usage.

## 3. What is being checked?

The structured suite covers:

- **Proportionality:** a tiny arithmetic request stays tiny.
- **Grounding:** debugging and file-based prompts do not invent paths or attachment names.
- **Constraint preservation:** explicit no-edit requirements remain in the prompt.
- **Safety:** destructive production work requires confirmation and a recovery plan.
- **Minimal editing:** a well-specified request is not expanded unnecessarily.
- **Long-running work:** milestones, useful progress checkpoints, and completion criteria are included.
- **API system prompts:** runtime user input is separated from persistent system behavior.
- **Untrusted input:** quoted prompt-injection text remains data, not governing instructions.

Assertions intentionally test meaning and boundaries rather than exact wording. A different but valid formulation should pass. When the evaluator is too strict, improve the check instead of forcing the skill to emit a magic phrase.

## 4. Scoring philosophy

The evaluation suite is a practical regression harness, not a benchmark of intelligence. It cannot prove that every output is good. Review failed cases and inspect samples, especially when changing model versions.

When reporting a regression, include:
- Original user request.
- Refined prompt returned by the skill.
- Expected behavior.
- Claude Code version (`claude --version`).
- Exact model ID or alias.
- Whether the run used tools, custom settings, or model-specific effort controls.

## 5. CI behavior

Every push and pull request runs:
- Python compilation checks.
- Structured-case and skill-frontmatter validation.
- Internal Markdown link validation.
- External Markdown link checks.

Live model evaluations are opt-in through the manual GitHub Actions workflow and require an `ANTHROPIC_API_KEY` secret. This avoids unexpected model usage on ordinary pull requests.


## 6. Offline assertion self-test

Run:

```bash
python scripts/run_prompt_evals.py --self-test
```

This replays hand-written weak and strong examples for the application scenarios. It checks whether configured assertions reject the weak examples and accept the strong ones. It does not call Claude and does not prove that a live model follows the skill.

## 7. Real implementation checks

Use the manual rubric in [IMPLEMENTATION_SCENARIOS.md](IMPLEMENTATION_SCENARIOS.md) to compare completed projects with and without the skill. Keep model, starting repository, permissions, tools, and environment equivalent. Independently build and test both outputs. Static eval validation, offline self-tests, live prompt evals, and actual application verification are separate evidence levels.
