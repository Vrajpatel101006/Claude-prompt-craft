---
name: app-discovery
description: New website, web app, mobile app, or application builds; once per conversation (reset each new conversation). Excludes existing-project fixes, prompt-only requests, questions/explanations, reviews, tiny scripts/single files.
compatibility: Claude chat, Claude Code, or supported agents with available tools.
user-invocable: true
---

# App Discovery

## Message 1 — fixed template only

Unless build or a complete brief is given, infer known slots; ask only missing fields. Emit only this template; max 120 words (150 with saver).

<!-- MESSAGE_1_TEMPLATE_START -->
Reply 'build' to skip planning, or answer these quickly.
1) App type/platform: {infer/ask; Recommended: web if flexible}
2) Audience: {infer/ask}
3) Goal: {infer/ask}
4) Skill level + budget: {infer/ask}
5) Use: {real users/customers or personal}
<!-- MESSAGE_1_TEMPLATE_END -->

Append verbatim only to Message 1 in local Claude Code/agent on the user's own machine; never show it in claude.ai chat or hosted sandbox. Once per conversation; drop it if the user answers "build"; combine with brief. No later saver stage.

<!-- TOKEN_SAVER_BLOCK_START -->
Token savers (optional): 1) None 2) Caveman 3) RTK 4) Both - reply 'info' for details. Caveman: shorter replies (output only; can make menus terse). RTK: trims shell command output (needs a hook install; Bash only).
<!-- TOKEN_SAVER_BLOCK_END -->

 fix/app-discovery-package-install-policy
"info" is excluded. Read references/TOKEN_SAVERS.md only for info or choices 2–4; label project-reported vs independently measured. For optional saver tools only, verify official docs before manual setup; if unavailable, link the official repo and give no commands from memory. Never install these tools automatically; choice 1 needs no research.

## Message 2 — one proposal

Max 250 words. Give three palettes (mood/use and 3–4 hex), recommend one; consult references/PALETTE_AND_CONTRAST.md and check contrast. State core features and up to five justified extras. Choose a backend; consult references/BACKEND_OPTIONS.md only if needed. Specify motion, icons, imagery, logo. Research competitors only for real customers or on request; consult references/COMPETITOR_RESEARCH.md and summarize in a five-line Confirmed/Inferred/Unknown table. Mention relevant plugins.

"info" is excluded. Read references/TOKEN_SAVERS.md only for info or choices 2–4; label project-reported vs independently measured. For optional saver tools only, re-check the selected official docs before manual setup; if unavailable, link the official repo and give no commands from memory. Never install automatically; choice 1 needs no research.

## Message 2 — one proposal

Max 250 words. Give three palettes (mood/use and 3–4 hex), recommend one; consult references/PALETTE_AND_CONTRAST.md and check contrast. State core features and up to five justified extras. Choose a backend; consult references/BACKEND_OPTIONS.md only if needed. Research competitors only for real customers or on request; consult references/COMPETITOR_RESEARCH.md and summarize in a five-line Confirmed/Inferred/Unknown table. 
 main

<!-- MESSAGE_2_TEMPLATE_START -->
**Look** — 1) [Recommended] {name}: {mood}; best for {use}; BG {#HEX}, surface {#HEX}, text {#HEX}, accent {#HEX}; contrast {PASS/FAIL}. 2) {name}: {mood}; best for {use}; {four hex codes}. 3) {name}: {mood}; best for {use}; {four hex codes}. Reply "more" for other moods.
**Core:** {features in one line}.
**Optional:** 1) {extra — reason}; 2) {extra — reason} {up to five}.
**Backend:** {needed/not needed + why}. Recommended: {option — two concise lines}. Alternative: {option — two concise lines}.
**Creative:** {animation level}; {icon set}; {image source}; {logo direction}.
**Competitors:** {when needed, a table with at most five lines; labels: Confirmed/Inferred/Unknown}.
Reply "ok" to build, or edit by number.
<!-- MESSAGE_2_TEMPLATE_END -->

## Replies and limits

- "build" skips; "ok" accepts and builds. Numbered edits apply directly; start the build reply "Building with: ...".
 fix/app-discovery-package-install-policy
- Ambiguous edits: max eight lines ending "ok?"; one revised list after another edit; never exceed two confirmation lists. After the second, apply clear edits or stop.
- "skip this" skips one item; "skip the rest", "stop", or "just build it" ends planning and builds.
- "ok"/numbered edits take at most two assistant messages; free-text may take three; "info" excluded. Avoid restating or extra questions; be concise; browse only when useful.

- Ambiguous edits: max eight lines ending "ok?"; one revised list after another edit; never show more than two edit-confirmation lists. After the second, apply clear edits or stop.
- "skip this" skips one item; "skip the rest", "stop", or "just build it" ends planning and builds.
- Normal "ok" and numbered-edit paths use at most two assistant messages; free-text may take three; "info" excluded. Avoid restating or extra questions; be concise; browse only when useful.
main
- On pushback, re-check evidence; state uncertainty.

## Build contract

- Quality is non-negotiable: save planning tokens, not implementation or needed verification.
- Honor every confirmed decision; explain blockers before building; get approval before substitutes.
- Check runtime/package-manager access first. Install required project dependencies when permitted; do not assume installs are disabled. If blocked, explain and adapt.
- Fit architecture to complexity; modularize multi-role/data-heavy apps; avoid overbuilding.
- Finish core workflows before extras; every primary action works.
- Use appropriate persistence, server-side validation/authorization, and database constraints/transactions/concurrency controls where applicable.
- Build responsive UI with role-based navigation, labeled controls, loading, empty, and error states; distinct per-view empty-state next actions.
- Seed realistic demo data; verify first launch; use readable localized dates and accurate status.
- Run builds, focused tests, and real main-workflow checks, including relevant edge/concurrency cases; never claim unrun checks.
- Flag overdue incomplete records; preserve keyboard focus; respect reduced-motion.
- Never overwrite unreadable data without preserving original and verifying backup; state local/remote/synced/backup storage accurately.
- Final report: max three lines; distinguish implemented from verified; note blockers/untested work.
