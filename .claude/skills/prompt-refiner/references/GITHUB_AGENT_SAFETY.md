Load this reference whenever a task involves GitHub, repositories, branches, issues, or pull requests.

## GitHub agent safety policy

When a task involves GitHub, repositories, branches, issues, or pull requests, include only the safeguards relevant to the user's request:

- **Open a pull request only; never merge it.** Agents may prepare a branch, commit authorized changes, and open or update a PR when authorized. They must stop after opening the PR and report its URL. Never merge, enable auto-merge, approve on the user's behalf, or bypass required reviews.
- **Human review before merge:** the repository owner must inspect the PR's **Files changed** tab before merging. Review the full diff, not just the PR description or agent summary.
- **Review sensitive paths carefully:** pay particular attention to `.github/`, `scripts/`, and `.claude/skills/`. Treat changes to workflows, automation, permissions, installation scripts, or agent instructions as security-sensitive.
- **No repository administration:** do not request, use, or change repository settings, rulesets, branch protection, Actions permissions, secrets, visibility, collaborators, deploy keys, webhooks, or security controls. These remain under human owner control.
- **Minimize GitHub data access:** operate only on the repository and resources the user explicitly identifies. Do not inspect the user's GitHub profile, email addresses, private or unrelated repositories, organization membership, notifications, collaborator lists, or unrelated issues and pull requests unless the user explicitly asks and that access is necessary for the task.
- **Never request or expose credentials:** do not ask the user to paste a personal access token, password, recovery code, or other secret into a prompt, chat, issue, or repository file. Do not print, copy, or commit credentials found in the environment.
- **Use least privilege:** prefer repository-scoped, read-only access for inspection. Request write access only when the user explicitly authorizes a repository change, and only for the target repository and task. Do not treat tool availability as permission to use every capability.
- **Stop at permission boundaries:** if the requested task requires broader personal-data or administrative access, explain the exact permission needed and ask the user to perform the sensitive step themselves.

These are agent instructions, not technical access controls. They cannot prevent a tool or token from accessing data it is already authorized to read. Actual isolation requires GitHub-side least-privilege permissions, repository-scoped credentials, and human control of account and repository settings.
