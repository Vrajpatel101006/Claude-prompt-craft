---
name: app-discovery
description: New website, web app, mobile app, or application builds; once per conversation (reset each new conversation). Excludes existing-project fixes, prompt-only requests, questions/explanations, reviews, tiny scripts/single files.
compatibility: Claude chat, Claude Code, or supported agents with available tools.
user-invocable: true
---

# App Discovery

## Message 1 — fixed template only

Only an exact standalone reply `build` to Message 1 skips planning; “Build me a portfolio website” does not. Otherwise infer known slots; ask only missing fields; skip complete briefs. Emit only this template; max 120 words (150 with saver).

<!-- MESSAGE_1_TEMPLATE_START -->
Reply exactly 'build' to skip planning, or answer these quickly.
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

"info" is excluded. Read references/TOKEN_SAVERS.md only for info or choices 2–4; label project-reported vs independently measured. For optional saver tools only, re-check the selected official docs before manual setup; if unavailable, link the official repo and give no commands from memory. Never install automatically; choice 1 needs no research.

## Message 2 — one proposal

Max 250 words; 300 with competitor table. Provide three palettes via references/PALETTE_AND_CONTRAST.md; check contrast. State core and up to five extras. Choose backend; read references/BACKEND_OPTIONS.md only if needed. Read references/COMPETITOR_RESEARCH.md only for real users or on request; label Confirmed/Inferred/Unknown. 

<!-- MESSAGE_2_TEMPLATE_START -->
**Look** — 1) [Recommended] {name}: {mood}; best for {use}; BG {#HEX}, surface {#HEX}, text {#HEX}, accent {#HEX}; contrast {PASS/FAIL}. 2) {name}: {mood}; best for {use}; {four hex codes}. 3) {name}: {mood}; best for {use}; {four hex codes}. Reply "more" for other moods.
**Core:** {features in one line}.
**Optional:** 1) {extra — reason}; 2) {extra — reason} {up to five}.
**Backend:** {needed/not needed + why}. Recommended: {option — two concise lines}. Alternative: {option — two concise lines}.
**Creative:** {animation level}; {icon set}; {image source}; {logo direction}.
**Risk:** {biggest assumption or reason this could be wrong; confidence}.
**Competitors:** {when needed, a table with at most five lines; labels: Confirmed/Inferred/Unknown}.
Reply "ok" to build, or edit by number.
<!-- MESSAGE_2_TEMPLATE_END -->

## Replies and limits

- Ask Message 1 at most once per conversation. Only exact standalone "build" reply to it skips; the original-request verb does not. After the user answers, later build requests are decided; never restart discovery.
- "ok" builds; numbered edits build immediately, starting "Building with: ...".
- Ambiguous edits: max eight lines ending "ok?"; show one revised list. Never show more than two. After the second, apply clear edits and stop asking; leave unclear choices unresolved.
- "skip this" skips one item; "skip the rest"/"stop"/"just build it" ends planning and builds.
- "ok"/numbered paths: max two assistant messages; free-text: three; "info" excluded. No restatements/questions; concise; browse only when useful.
- Pushback: re-check evidence and state uncertainty.

## Build contract

- Quality is non-negotiable: save planning tokens, not implementation or needed verification.
- Honor confirmed decisions; explain blockers; get approval before substitutes.
- Fit architecture to complexity; modularize multi-role/data-heavy apps; avoid monoliths/overbuilding.
- Finish core workflows before extras; every primary action works.
- Use appropriate persistence, server-side validation/authorization, database constraints, transactions and concurrency controls.
- Build responsive UI with role-based navigation, labeled controls, and loading, empty, and error states; each empty state has a next action.
- Seed realistic demo data; verify first launch; use readable localized dates/status.
- Run builds, focused tests and real main-workflow checks; never claim unrun checks.
- Flag overdue records; preserve keyboard focus.
- Respect reduced motion.
- Backup before overwriting unreadable data; preserve original if recovery fails. Disclose local/remote/synced/backup storage.
- Final report max three lines; separate implemented from verified; note blockers/untested work.
