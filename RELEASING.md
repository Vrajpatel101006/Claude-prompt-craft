# Releasing

Releases are created from GitHub Actions so the version tag and GitHub Release are generated together.

## Before releasing

1. Update `CHANGELOG.md` and move completed items into a dated version section.
2. Run the local checks:
   ```bash
   python scripts/run_prompt_evals.py --validate-only
   python scripts/validate_repo.py
   ```
3. When Claude Code CLI is available and authenticated, run the live evals:
   ```bash
   python scripts/run_prompt_evals.py --live
   ```
4. Confirm README installation instructions and links are current.
5. Review the diff and make sure no credentials or private test data are included.

## Create a release

1. Open the repository's **Actions** tab.
2. Select **Create tagged release**.
3. Choose **Run workflow**.
4. Enter a semantic version tag such as `v0.1.0` and a release title.
5. Run the workflow and verify the new tag and GitHub Release page.

The workflow uses GitHub's `GITHUB_TOKEN` with `contents: write`. No tag is created merely by merging changes into main.
