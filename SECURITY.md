# Security Policy

Claude Prompt Craft is a public guide and a collection of prompt-refinement instructions. The repository also contains small validation, packaging, and installation utilities.

## Supported version

Security fixes are made against the latest version on the default `main` branch. Older releases are not guaranteed to receive fixes.

## Report a vulnerability privately

Please do not publish exploit details, credentials, or proof-of-concept material in a public issue or pull request.

Use GitHub's **Report a vulnerability** feature from the repository's **Security → Advisories** page when it is enabled. The repository owner must enable private vulnerability reporting under **Settings → Advanced Security** before this form is available.

If the private-report button is not visible, contact the maintainer through the GitHub profile only to request a private reporting channel. Do not include exploit details or secrets in that initial public contact.

When a private channel is available, include:
- The affected file, workflow, installer, or release.
- The impact and realistic conditions required to reproduce it.
- Minimal reproduction steps that do not access another person's data or services.
- Any suggested mitigation.

Do not test against other users, real credentials, production services, or systems you do not own. If a credential is exposed, revoke or rotate it immediately with the issuing provider.

## Scope

Reports may cover this repository's:
- Prompt Refiner skill instructions and packaged skill content.
- GitHub Actions workflows and release automation.
- Windows and macOS/Linux installation scripts.
- Python validation and packaging utilities.

Issues in Anthropic's Claude products, GitHub, or other upstream services should be reported to their respective maintainers unless this repository introduces a distinct, demonstrable vulnerability.

## Response

The maintainer will review reports and coordinate a fix and disclosure where appropriate. No fixed response or resolution time is promised. Please allow time for investigation before public disclosure.
