# Owner checklist: GitHub repository security settings

Only the repository owner should use this checklist to review or change repository settings. Repository files document the intended policy; they do not switch GitHub settings on automatically.

## Intended access policy

- Write access is reserved for the repository owner and collaborators the owner explicitly trusts.
- Outside contributors do not need collaborator or write access. They should fork the public repository and submit pull requests.
- Every change to `.claude/skills/prompt-refiner/` requires the owner's review before merge.
- The repository's [CODEOWNERS file](../.github/CODEOWNERS) assigns `@Vrajpatel101006` across the repository and explicitly to `.github/`, `scripts/`, and `.claude/skills/`.
- CODEOWNERS does not by itself prevent direct pushes or require reviews. The owner must activate a branch ruleset for GitHub to enforce pull requests and Code Owner approval.

## Current state checked on 2026-12-09

- GitHub reported `main` as `protected: false`.
- The repository rulesets endpoint returned an empty list. No repository-level branch or tag rulesets were present in that result.
- The connected GitHub integration could not read the collaborator list, Actions repository settings, secret-scanning settings, Dependabot-alert state, private vulnerability reporting, or legacy tag-protection endpoint. Those settings are **unverified**; do not assume they are enabled.

Recheck these settings in GitHub before relying on the intended policy. This snapshot is not a guarantee that settings remain unchanged.

## 1. Check who has write access

1. Open the repository on GitHub.
2. Select **Settings → Collaborators** (or **Collaborators and teams** if that label is shown).
3. Review the owner, collaborators, and teams with **Write**, **Maintain**, or **Admin** access.
4. Keep write-capable access limited to the owner and people the owner explicitly trusts.
5. Do not give outside contributors write access merely so they can propose a change. Ask them to use a fork and pull request.

This guide does not add or remove collaborators. The owner should review the actual list in GitHub.

## 2. Protect the main branch

1. Open **Settings → Rules → Rulesets**.
2. Create a **New branch ruleset**.
3. Set enforcement status to **Active** and target the `main` branch.
4. Enable **Require a pull request before merging**.
5. Require at least **1 approving review**.
6. Enable **Require review from Code Owners**. The CODEOWNERS file assigns the owner as reviewer for every path, including the skill.
7. Under required status checks, select the successful static job from the **Quality checks** workflow. In the current workflow file its job/check name is **Static validation and links**; select the actual check shown by GitHub rather than entering an unobserved name.
8. Enable **Block force pushes** and **Restrict deletions** (the ruleset's branch-deletion restriction).
9. Decide whether the ruleset applies to administrators. Including administrators gives the strongest enforcement, but the owner cannot approve their own pull request. For contributor-authored skill changes, require the owner as Code Owner and wait for the owner's approval. For an owner-authored skill change, GitHub cannot record an owner self-approval. The owner must inspect the diff personally and either (a) use a narrowly scoped owner bypass after that review, recording it as an exception without an independent approval, or (b) arrange an independent trusted reviewer and understand that adding that reviewer as a Code Owner lets them satisfy the Code Owner requirement on other PRs too. There is no GitHub setting that makes an author approve their own PR.

A required Code Owner review makes contributor-authored skill changes wait for the owner. Keep the owner as the sole CODEOWNER if the policy is that only the owner may satisfy that review; use an owner-only bypass deliberately for owner-authored changes after personally reviewing the diff.

## 3. Set Actions workflow permissions and fork approvals

1. Open **Settings → Actions → General**.
2. Under **Workflow permissions**, set the default `GITHUB_TOKEN` permission to **Read repository contents permission**.
3. Keep the option allowing GitHub Actions to create and approve pull requests disabled unless a specific workflow needs it.
4. Under **Fork pull request workflows**, require approval for workflows originating from outside contributors' forks (choose the most restrictive approval option available for the repository).

Individual workflows should continue declaring their own minimal permissions. The release workflow intentionally gives `contents: write` only to its release job.

## 4. Enable secret scanning and push protection

1. Open **Settings → Advanced Security**.
2. Check the status of **Secret scanning** and enable secret-scanning alerts if GitHub offers the setting.
3. Enable **Push protection** for supported secret types.
4. Review any existing alerts privately and revoke or rotate any real credential that was exposed.

Do not test push protection with a real secret. Use GitHub's documented test value or a safe test procedure.

## 5. Enable Dependabot alerts

1. Open **Settings → Advanced Security**.
2. Enable the **Dependency graph** if it is offered.
3. Enable **Dependabot alerts**.
4. Enable **Dependabot security updates** if available.

The existing `.github/dependabot.yml` checks GitHub Actions references weekly. That update schedule is separate from Dependabot vulnerability alerts and security updates.

## 6. Enable private vulnerability reporting

1. Open **Settings → Advanced Security**.
2. Find **Private vulnerability reporting** and enable it.
3. Open the repository's **Security → Advisories** page and confirm that **Report a vulnerability** is available to visitors.

See [SECURITY.md](../SECURITY.md) for the reporting policy.

## 7. Restrict creation of release tags

1. Open **Settings → Rules → Rulesets**.
2. Create a **New tag ruleset**.
3. Target tag names matching `v*` (the release workflow accepts `vMAJOR.MINOR.PATCH`).
4. Enable the rule restricting tag creation.
5. Restrict bypass access to the repository owner. If GitHub requires the release automation to be listed as a bypass actor for the workflow's `GITHUB_TOKEN` to create the tag, add only the GitHub Actions integration used by this repository's manually dispatched, `main`-only release workflow; verify this behavior before relying on it.
6. Keep tag update and deletion restrictions enabled if available and appropriate for the project.

The release workflow validates version syntax and runs from `main`, but workflow validation is not a substitute for a tag-creation rule that limits who can create matching tags.

## 8. Verify the final configuration

After the owner changes settings, re-open each page and verify the saved state:

- Only the owner and trusted collaborators have write-capable repository access.
- A pull request is required to update `main`.
- At least one approval and Code Owner approval are required.
- The Quality checks static job must pass before merge.
- Force pushes and branch deletion are blocked.
- The Actions default token permission is read-only and fork workflow approvals are required.
- Secret scanning, push protection, Dependabot alerts, and private vulnerability reporting show enabled.
- A tag ruleset restricts creation of `v*` tags.

Do not describe any item as enabled until the owner has verified it in GitHub.
