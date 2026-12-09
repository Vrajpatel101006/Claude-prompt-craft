# Contributing

Thanks for helping improve Claude Prompt Craft.

## Before changing the skill

1. Read the relevant guidance in `docs/PROMPT_ENGINEERING_GUIDE.md` and `docs/MODEL_SPECIFIC_GUIDANCE.md`.
2. Add or update a structured regression case in `tests/prompt_refiner_cases.json`.
3. Update `.claude/skills/prompt-refiner/SKILL.md` or its reference file with the smallest effective change.
4. Run the static validators:
   ```bash
   python scripts/run_prompt_evals.py --validate-only
   python scripts/validate_repo.py
   ```
5. When Claude Code CLI is available and authenticated, run live model evaluations:
   ```bash
   python scripts/run_prompt_evals.py --live
   ```
6. Update README, docs, or CHANGELOG when user-facing behavior changes.

## Evaluation expectations

- Put each case in structured JSON with a stable, unique ID.
- Assertions should test intent preservation, grounding, proportionality, output requirements, or safety—not exact wording.
- Keep a simple input simple; do not reward longer output by default.
- Add a regression case for any reported prompt failure.
- Record the Claude Code version and model ID for live evaluations when reporting results.
- Live model evaluations are not run on every pull request because they require an authenticated CLI and may consume usage. CI validates the evaluation data and repository structure on every pull request.

## Contribution principles

- Prefer grounded, observable instructions over generic adjectives.
- Keep the skill body concise because it is loaded when invoked.
- Do not optimize prompts for verbosity.
- Keep product-specific behavior linked to official documentation.
- Do not include credentials, private data, or copied video transcripts.
- Clearly label assumptions and version-specific details.
