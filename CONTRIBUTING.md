# Contributing

Thanks for helping improve Claude Prompt Craft.

## Before changing the skill

1. Read the relevant section in `docs/PROMPT_ENGINEERING_GUIDE.md`.
2. Add a regression case to `tests/PROMPT_REFINER_EVALS.md` that demonstrates the problem.
3. Update `.claude/skills/prompt-refiner/SKILL.md` or its reference file with the smallest effective change.
4. Run the full evaluation list mentally or with Claude Code, checking intent preservation, proportionality, uncertainty handling, and safety.
5. Update the README or guide if user-facing behavior or installation changes.

## Contribution principles

- Prefer grounded, observable instructions over generic adjectives.
- Keep the skill body concise because it is loaded into the model's context when used.
- Do not optimize prompts for verbosity.
- Keep product-specific behavior linked to official documentation.
- Do not include credentials, private data, or copied video transcripts.
- Clearly label assumptions and version-specific details.
