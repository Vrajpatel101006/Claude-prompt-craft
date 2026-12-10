# Changelog

All notable changes to Claude Prompt Craft are documented here.

## [Unreleased]

### Added
- Release workflow builds a versioned Claude chat skill ZIP and a matching SHA-256 checksum, then uploads both to the GitHub Release.
- Repository-wide CODEOWNERS entries for the owner, including explicit workflow, script, and skill-directory ownership.
- README instructions for downloading, checksum-verifying, and installing release assets without cloning or repository write access.
- Contributor and owner security-setting instructions that distinguish repository policy from GitHub-enforced controls.

### Changed
- Release publishing checks out `main` with persisted credentials disabled and reuses the quality workflow's pinned checkout and Python setup actions and Python 3.12.
- The release workflow builds the chat ZIP only after its main-branch and semantic-tag validation job succeeds.
- Contribution guidance reserves write access for the owner and trusted collaborators, directs outside contributors to forks and pull requests, and requires owner review for all skill changes.
- Security documentation provides owner-operated steps for branch and tag rules, workflow permissions, secret protection, dependency alerts, and private vulnerability reporting without claiming unverified settings are enabled.
- Clarify the self-approval limitation for owner-authored pull requests and the controlled exception needed when the owner is the author.
