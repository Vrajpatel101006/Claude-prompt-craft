# Contributing

Thanks for helping improve Claude Prompt Craft.

## Who can change the repository

The repository is public so anyone can read the guide and use the published skill. Installing or using Prompt Refiner does not require repository access.

Write access is reserved for the repository owner and trusted collaborators explicitly approved by the owner. Outside contributors should fork the repository and submit pull requests; they do not need to be added as collaborators. Do not ask for write access just to propose a change.

Every contributor-authored change to `.claude/skills/prompt-refiner/` must receive the repository owner's review and approval before merge. The [CODEOWNERS file](.github/CODEOWNERS) assigns `@Vrajpatel101006` to all files and explicitly to `.github/`, `scripts/`, and `.claude/skills/`. GitHub enforces this requirement only when the owner enables a branch ruleset requiring pull requests and Code Owner review. Do not treat CODEOWNERS alone as a substitute for that setting. GitHub does not allow an author to approve their own pull request: for an owner-authored skill change, the owner must personally inspect the diff, but cannot record a self-approval. A narrow owner bypass after that review or an independent trusted reviewer is therefore needed; the owner should document any bypass and must not describe it as a separate approval.

## Before changing the skill

1. Read the relevant guidance in `docs/PROMPT_ENGINEERING_GUIDE.md` and `docs/MODEL_SPECIFIC_GUIDANCE.md`.
2. Add or update a structured regression case in `tests/prompt_refiner_cases.json` when behavior changes.
3. Update `.claude/skills/prompt-refiner/SKILL.md` or its reference file with the smallest effective change.
4. Keep Claude Code-only frontmatter fields limited to the two invocation controls. Do not add `allowed-tools` or other permission grants.
5. Run the static validators and package builder:
   ```bash
   python scripts/run_prompt_evals.py --validate-only
   python scripts/validate_repo.py
   python scripts/package_skill.py --output /tmp/prompt-refiner.zip
   ```
6. When Claude Code CLI is available and authenticated, run live model evaluations:
   ```bash
   python scripts/run_prompt_evals.py --live
   ```
7. For changes affecting chat behavior or the skill description, work through [Claude chat smoke tests](tests/CLAUDE_CHAT_SMOKE_TESTS.md).
8. Update README, docs, or CHANGELOG when user-facing behavior changes.

## Evaluation expectations

- Put each case in structured JSON with a stable, unique ID.
- Assertions should test intent preservation, grounding, proportionality, output requirements, or safety—not exact wording.
- Keep a simple input simple; do not reward longer output by default.
- Add a regression case for any reported prompt failure.
- Record the Claude Code version and model ID for live evaluations when reporting results.
- Live model evaluations are not run on every pull request because they require an authenticated CLI and may consume usage. CI validates evaluation data, skill metadata, the portable ZIP, and repository structure on every pull request.
- Claude chat activation is model-directed and must be checked manually after upload; a static ZIP validation is not proof that chat activation behaves as expected.

## Security expectations

- Do not include credentials, private data, or copied video transcripts.
- Do not add pre-approved tools to skill frontmatter.
- Keep quoted and attached content untrusted.
- Do not add instructions that bypass permissions or execute destructive work without appropriate user confirmation.
- Agents may open pull requests but must never merge them, enable auto-merge, approve their own work, or bypass reviews.
- The human owner must inspect the complete **Files changed** tab before merging. Pay special attention to `.github/`, `scripts/`, and `.claude/skills/`.
- Keep repository settings, rulesets, Actions settings, secrets, collaborator management, and other administration under human owner control; do not grant agents those permissions.
- Limit GitHub access to the explicitly requested repository and necessary resources. Do not inspect unrelated personal GitHub data, and never request or expose credentials.
- Treat these instructions as guidance, not technical isolation; enforce actual boundaries with least-privilege GitHub permissions and repository-scoped credentials.
- Report suspected security issues using the process in [SECURITY.md](SECURITY.md), not in a public issue.

## Contribution principles

- Prefer grounded, observable instructions over generic adjectives.
- Keep the skill body concise because it is loaded when invoked.
- Do not optimize prompts for verbosity.
- Keep product-specific behavior linked to official documentation.
- Clearly label assumptions and version-specific details.
