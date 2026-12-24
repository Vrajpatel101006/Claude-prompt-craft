# Changelog

All notable changes to Claude Prompt Craft are documented here.

## [Unreleased]

### Changed
- Aligned both Claude directory plugin manifests to version 0.6.5, matching the next planned repository release after v0.6.4.
- Added Anthropic-native plugin eval suites: App Discovery task-manager build quality and existing-project trigger exclusion; Prompt Refiner explicit-request activation and ordinary-request non-activation.
- Documented optional Caveman and RTK as separate, user-selected, user-installed third-party tools that are not bundled or installed automatically.
- Replaced App Discovery's unverified high-quality-build guarantee with an accurate description of its discovery brief and implementation guidance.
- Added two independently submittable Claude directory plugin bundles: App Discovery and Prompt Refiner. Both use a shared SVG brand logo through each plugin manifest's icon field, with distinct listing names, descriptions, and keywords.
- Added the Claude directory submission guide and CI validation for plugin manifests, icons, READMEs, and synchronized skill/reference copies.
- Kept the original .claude/skills structure, install scripts, and Claude chat ZIP release workflow unchanged.
- App Discovery now gathers requirements first: Message 1 asks audience and goal, visual direction, key screens and stack; Message 2 proposes a design system, screens, responsive and motion behavior, and testable acceptance criteria. The token-saver question moved after Message 2 and is never shown in quality mode.
- Added quality mode ("don't worry about tokens", "best result"): no token-saver question, a fuller proposal, and a first-pass build against every acceptance item.
- Added references/DESIGN_BAR.md, a modern-UI bar read once before UI work; the build contract requires it, plus efficient build habits and targeted verification.
- Raised Message 1 to 150 words, Message 2 to 400 words (500 with a competitor table or in quality mode), and the App Discovery SKILL.md cap to 900 words. The token-reduction gate remains 50%; actual reduction is measured in the PR checks.
- stop and just build it now fill every open slot with its recommended default and build with no further round; unclear choices after the second confirmation also take the recommended default.
- Description excludes build/CI/compile errors so a build failure is not treated as a new app request.
- Validators reject removed design/UX spec slots, quality-mode rules, token-saver placement, and design-bar requirements, with mutation tests.
- Installer tests skip PowerShell locally when pwsh is unavailable; CI (CI=true) and --require-powershell still require it.
- Clarified that only an exact standalone `build` reply to Message 1 skips planning; initial-request wording does not. Message 1 is asked at most once per conversation.
- Added the Message 2 Risk/confidence field and conditional 250/300-word limit.
- Updated Bash and PowerShell installers to install both skills by default, with per-skill selection.
- Added build-contract mutation tests and temporary-project tests for both installers.


### Added
- App Discovery mandatory Build Quality Contract: preserve implementation quality while saving tokens; require complexity-fit architecture, working core workflows, appropriate persistence/security, demo verification, responsive role-aware UI, focused workflow tests, and honest reporting.
- App Discovery Stage 9 post-confirmation build brief: one self-contained copy-paste specification covering every confirmed decision and dropped item, reusable in a new chat with or without the skills.
- App Discovery build fidelity gate and finish check: block on unavailable confirmed decisions rather than silently substituting, and verify readable dates, per-view empty states, overdue indicators, focus retention, and backup-before-overwrite data protection.
- Prompt Refiner task-specific application-building, UI-building, and GitHub safety references that load only when relevant; validators and Claude chat ZIP manifests updated for the references.
- App Discovery skill for new website, web app, mobile app, and application requests, with a one-time Guided discovery / Just build it choice, a nine-stage guided flow, an explicit Stage 9 approval gate, and a direct-build path.
- App Discovery's five required Stage 2 palette moods (premium/luxury, vintage/retro, minimal, bold, and dark mode), with WCAG contrast calculations and trend/example sourcing when web search is available.
- App Discovery interruption handling: skip only the current stage/question and continue, or explicitly skip the rest/stop/just build to summarize decisions and build directly.
- App Discovery's Stage 8 local-machine gate, dated token-saver summary, post-selection official-docs check, and safe fallback when current install steps cannot be verified (official repo links only; no remembered commands).
- App Discovery references for five-palette WCAG contrast calculations, competitor stack evidence labels, backend architecture trade-offs, and sourced optional token-saving tools.
- App Discovery structured trigger/stage evaluations, weak/strong offline samples, and manual Claude chat activation tests for trigger, interruption, and environment gating.
- Context-aware software-building guidance for user workflows, proportionate frontend/backend/full-stack architecture, data integrity, security, accessibility, and honest verification.
- Eight new evaluation scenarios, offline weak/strong assertion samples, and a manual real-implementation comparison rubric.
- A greenfield UI prompt evaluation covering personal-content integrity, distinctive design direction, React project structure, responsive viewports, rendered-page verification, and truthful links.

- GitHub agent safety policy for PR-only workflows, human diff review, least-privilege data access, and owner-controlled repository administration.
- Ignore Python bytecode and cache directories generated by validation scripts.
- Claude chat-compatible Agent Skills ZIP packaging that removes Claude Code-only frontmatter fields.
- Claude chat activation smoke tests and cross-platform installation instructions.
- Security policy, repository security-settings guide, and weekly Dependabot checks for GitHub Actions.
- SHA-pinned GitHub Actions and stricter tagged-release validation.
- Pinned Claude Code CLI installation for optional live evaluations without piping a remote installer into a shell.
- Release workflow builds a versioned Claude chat skill ZIP and a matching SHA-256 checksum, then uploads both to the GitHub
  
  Release.
- Repository-wide CODEOWNERS entries for the owner, including explicit workflow, script, and skill-directory ownership.
- README instructions for downloading, checksum-verifying, and installing release assets without cloning or repository write access.
- Contributor and owner security-setting instructions that distinguish repository policy from GitHub-enforced controls.

### Changed
- Replaced App Discovery's nine-stage sequence with fixed Message 1 and Message 2 templates, direct build, immediate numbered edits, and at most two compact free-text edit confirmations.
- Added git-baseline token measurements for direct, guided, researched, local token-saver, and one-free-text-edit paths; path (b) must improve by at least 50%.
- App Discovery descriptions, templates, skill size, and conditionally loaded references are now checked against their explicit word caps.
- Claude chat packaging and tagged releases now build separate Prompt Refiner and App Discovery ZIPs with matching SHA-256 checksums.
- Quality CI now packages and checks the exact Markdown contents of both skill ZIPs; existing GitHub Actions full-SHA pins are unchanged.
- Prompt Refiner points new-app UI requests to App Discovery without changing its manual-only invocation policy.
- Prompt Refiner now distinguishes prompt-only, planning, review, and implementation intent while preserving essential requirements and keeping enhancements optional.
- Backend persistence is required only when durable data is needed; the small-script eval distinguishes unnecessary feature requirements from negative mentions of those features.
- Prompt Refiner now gives UI-building tasks explicit design, project-structure, truthful-content, link/functionality, and verification guidance; it asks when prompt-only versus execution intent is unclear and reports only material assumptions.
- Consolidated duplicate mode descriptions and made the GitHub agent safety policy authoritative in `SKILL.md`.
- Once invoked, Prompt Refiner now refines the request and performs the task (refine and run). Asking for "the prompt" or "prompt only" returns just the prompt without running anything. Invocation remains opt-in and the skill still does not pre-authorize tools.
- Release publishing checks out `main` with persisted credentials disabled and reuses the quality workflow's pinned checkout and Python setup actions and Python 3.12.
- The release workflow builds the chat ZIP only after its main-branch and semantic-tag validation job succeeds.
- Contribution guidance reserves write access for the owner and trusted collaborators, directs outside contributors to forks and pull requests, and requires owner review for all skill changes.
- Security documentation provides owner-operated steps for branch and tag rules, workflow permissions, secret protection, dependency alerts, and private vulnerability reporting without claiming unverified settings are enabled.
- Clarify the self-approval limitation for owner-authored pull requests and the controlled exception needed when the owner is the author.
