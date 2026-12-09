# Releasing

Releases are created from GitHub Actions. Each release contains a versioned Claude chat skill ZIP and a SHA-256 checksum so users can install the skill without cloning the repository or receiving repository access.

## Before releasing

1. Update `CHANGELOG.md` and move completed items into a dated version section.
2. Run the local checks:
   ```bash
   python scripts/run_prompt_evals.py --validate-only
   python scripts/validate_repo.py
   python scripts/package_skill.py --output /tmp/prompt-refiner-check.zip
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
6. Run the workflow. It checks out `main`, uses Python 3.12, builds `prompt-refiner-v0.1.0.zip` using `scripts/package_skill.py`, and creates `prompt-refiner-v0.1.0.zip.sha256`.
7. Confirm the GitHub Release contains both assets:
   - `prompt-refiner-v0.1.0.zip`
   - `prompt-refiner-v0.1.0.zip.sha256`

The tag is validated against `^v[0-9]+\.[0-9]+\.[0-9]+$`. The workflow must be dispatched from `main`. The validation job has `contents: read`; only the release job has `contents: write`. Checkout and Python setup use the same SHA-pinned actions and Python version as the quality workflow, and checkout disables persisted credentials. The release action is pinned to a full commit SHA.

## Verify the downloaded asset

Download the ZIP and its matching `.sha256` file from the public [GitHub Releases](https://github.com/Vrajpatel101006/Claude-prompt-craft/releases) page. Keep both files in the same directory.

macOS / Linux:

```bash
sha256sum -c prompt-refiner-v0.1.0.zip.sha256
```

Windows PowerShell:

```powershell
$zip = ".\prompt-refiner-v0.1.0.zip"
$checksum = ".\prompt-refiner-v0.1.0.zip.sha256"
$expected = (Get-Content $checksum).Split()[0].ToLowerInvariant()
$actual = (Get-FileHash $zip -Algorithm SHA256).Hash.ToLowerInvariant()
if ($actual -ne $expected) { throw "SHA-256 checksum mismatch." }
"Checksum verified."
```

Do not install an archive whose checksum does not match. After verification, follow the README instructions for [installing without cloning](README.md#install-without-cloning).

No tag or release is created merely by merging changes into `main`.
