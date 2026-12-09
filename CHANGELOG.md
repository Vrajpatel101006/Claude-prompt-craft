# Changelog

All notable changes to Claude Prompt Craft are documented here.

## [Unreleased]

### Added
- Claude chat-compatible Agent Skills ZIP packaging that removes Claude Code-only frontmatter fields.
- Claude chat activation smoke tests and cross-platform installation instructions.
- Security policy, repository security-settings guide, and weekly Dependabot checks for GitHub Actions.
- SHA-pinned GitHub Actions and stricter tagged-release validation.
- Pinned Claude Code CLI installation for optional live evaluations without piping a remote installer into a shell.

### Changed
- Prompt Refiner is explicitly user-invoked in Claude Code by default and does not pre-authorize tools.
- Claude chat guidance now distinguishes uploaded files and enabled chat tools from Claude Code repository and terminal access.
- Live evaluation keys are scoped to the check and evaluation steps; pull requests cannot trigger paid live evaluations.
- Release publishing runs separately from read-only validation and receives write permission only in the release job.
- Always-on prompt refinement remains an optional personal preference rather than the default.
