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

"info" is excluded. Read references/TOKEN_SAVERS.md only for info or choices 2–4; label project-reported vs independently measured. For 2–4, re-check the selected official docs before manual steps; if unavailable, link official repo and give no commands from memory. Never install automatically; choice 1 needs no research.

## Message 2 — one proposal

Max 250 words. Three palettes (name/mood/use, 3–4 hex); one recommended. Read references/PALETTE_AND_CONTRAST.md only for palettes; check/report contrast. "more" shows other moods. Core one line; max five optional extras. Decide backend need; read references/BACKEND_OPTIONS.md only if needed; recommend one option + alternative. Include motion/icons/imagery/logo. Competitors: research only for real customers or on request; then read references/COMPETITOR_RESEARCH.md and use max-five-line Confirmed/Inferred/Unknown table. Mention relevant plugins; load references only when needed.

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

- "build" skips; "ok" accepts Message 2 and builds.
- Numbered edits apply directly; build reply starts "Building with: ..."; no confirmation.
- Ambiguous/free-text: max eight lines ending "ok?". Show one revised list after another edit; never show more than two edit-confirmation lists. After the second, apply clear edits only or stop; "ok" builds.
- "skip this" skips only that item; "skip the rest", "stop", or "just build it" ends planning and builds without summary.
- Normal "ok" and numbered-edit paths use at most two assistant messages; free-text may use three; "info" excluded. No restatement or extra questions; concise reasons; web only when needed.
- On pushback, re-check evidence, correct errors, and state uncertainty.

## Build contract

- Quality is non-negotiable: save planning tokens, not implementation or needed verification.
- Honor every confirmed decision; explain blockers before building; get approval before substitutes.
- Fit architecture to complexity; modularize multi-role/data-heavy apps; avoid monoliths/overbuilding.
- Finish core workflows before extras; every primary action works.
- Use appropriate persistence, server-side validation/authorization, and database constraints/transactions/concurrency controls where applicable.
- Build responsive UI with role-based navigation, labeled controls, loading, empty, and error states; distinct per-view empty-state next actions.
- Seed realistic demo data; verify first launch; use readable localized dates and accurate status.
- Run builds, focused tests, and real main-workflow checks, including relevant edge/concurrency cases; never claim unrun checks.
- Flag overdue incomplete records; preserve keyboard focus; respect reduced-motion.
- Never overwrite unreadable data without preserving original and verifying backup; state local/remote/synced/backup storage accurately.
- Final report: max three lines; distinguish implemented from verified; note blockers/untested work.
