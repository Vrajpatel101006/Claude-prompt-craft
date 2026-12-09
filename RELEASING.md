# Releasing

Releases are created from GitHub Actions. The workflow validates the requested version tag before publishing a GitHub Release.

## Before releasing

1. Update `CHANGELOG.md` and move completed items into a dated version section.
2. Run the local checks:
   ```bash
   python scripts/run_prompt_evals.py --validate-only
   python scripts/validate_repo.py
   python scripts/package_skill.py
   ```
3. When Claude Code CLI is available and authenticated, run the live evals:
   ```bash
   python scripts/run_prompt_evals.py --live
   ```
4. For changes affecting chat packaging, activation, or skill metadata, perform the [Claude chat smoke tests](tests/CLAUDE_CHAT_SMOKE_TESTS.md).
5. Confirm README installation instructions and links are current.
6. Review the diff and make sure no credentials or private test data are included.
7. Update the pinned Claude Code CLI version in `.github/workflows/quality.yml` only after reviewing the official release and verifying that the live eval runner is compatible.

## Create a release

1. Merge the intended release changes into `main`.
2. Open the repository's **Actions** tab.
3. Select **Create tagged release**.
4. Choose **Run workflow** from the `main` branch.
5. Enter a semantic version tag such as `v0.1.0` and a release title.
6. Run the workflow and verify the new tag and GitHub Release page.

The workflow rejects runs started from a branch other than `main` and accepts tags matching `vMAJOR.MINOR.PATCH`. The validation job uses read-only permissions. Only the separate release job receives `contents: write`, and the release action is pinned to a full commit SHA.

No tag is created merely by merging changes into main.
