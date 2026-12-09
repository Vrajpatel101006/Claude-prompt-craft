# GitHub repository security settings

Files committed to the repository cannot switch on all GitHub security controls. A repository owner must enable these options in GitHub Settings.

## 1. Enable private vulnerability reporting

1. Open the Claude Prompt Craft repository on GitHub.
2. Select **Settings → Advanced Security**.
3. Find **Private vulnerability reporting** and select **Enable**.
4. Confirm that the repository's **Security → Advisories** page now shows **Report a vulnerability** to visitors.

This activates the private disclosure route described in [SECURITY.md](../SECURITY.md). GitHub's official instructions are in [Enabling private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/configuring-private-vulnerability-reporting-for-a-repository).

## 2. Enable secret protection

On the same **Advanced Security** page:

1. Enable **Secret Protection** if GitHub offers the option.
2. Enable secret-scanning alerts for the repository.
3. Enable **Push protection** so GitHub can block supported secrets before they are pushed.

Public repositories receive baseline secret scanning, but the owner should verify that alerts and push protection are enabled. See [GitHub's secret-scanning setup](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/detect-secret-leaks/enable-secret-scanning) and [push-protection setup](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/prevent-future-leaks/enable-push-protection).

## 3. Protect the main branch

1. Open **Settings → Rules → Rulesets**.
2. Create a branch ruleset with enforcement set to **Active** and target branch `main`.
3. Require a pull request before changes can merge.
4. Require the **Static validation and links** status check after it has appeared from a successful workflow run.
5. Block force pushes and branch deletion.
6. For a solo-maintainer project, do not require an approving review from another person unless a second reviewer is available. Keep any bypass permission limited to the maintainer and use it only for emergencies.

GitHub documents these rules in [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets).

## 4. Keep commit email private (optional)

To hide your personal email in future commits, enable **Keep my email addresses private** in GitHub account settings and configure your local Git `user.email` to the GitHub-provided `noreply` address.

This changes future commits only. Do not rewrite the existing public history just to change an email address unless you have a separate, deliberate history-rewrite plan.

## Verification

After changing the settings, confirm:
- A visitor can see the private vulnerability-reporting option.
- A test push containing a supported dummy secret is blocked (do not test with a real credential).
- A pull request to `main` requires the static validation check.
- Force-push and branch deletion are blocked for `main`.

These are account-level configuration steps; adding this file does not enable them automatically.
