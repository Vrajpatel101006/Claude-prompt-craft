---
name: app-discovery
description: Use for any request to create a NEW website, web app, mobile app, or application from scratch (build me an app, make a site); once per conversation (reset each new conversation). Excludes existing-project fixes, build/CI/compile errors, prompt-only requests, questions/explanations, reviews, tiny scripts/single files.
compatibility: Claude chat, Claude Code, or supported agents with available tools.
user-invocable: true
---

# App Discovery

## Message 1 — fixed template only

Only an exact standalone reply `build` to Message 1 skips planning; “Build me a portfolio website” does not. Otherwise infer known slots; ask only missing fields; skip complete briefs. Requirements come first: no token-saver question here. Emit only this template; max 150 words.

<!-- MESSAGE_1_TEMPLATE_START -->
Reply exactly 'build' to skip planning, or answer these quickly.
1) App type/platform: {infer/ask; Recommended: web if flexible}
2) Audience + goal: {infer/ask}
3) Use: {real users/customers or personal}
4) Visual direction: {infer/ask; e.g. modern minimal, bold, premium, playful, dark-first}
5) Key screens: {infer/ask}
6) Stack + skill level + budget: {infer/ask}
<!-- MESSAGE_1_TEMPLATE_END -->

## Message 2 — one proposal

Max 400 words; 500 with competitor table or in quality mode. Read references/PALETTE_AND_CONTRAST.md for three palettes; check contrast. Read references/DESIGN_BAR.md once; derive Design system, Screens, Responsive + motion and testable Acceptance from it. Read references/BACKEND_OPTIONS.md only if a backend is needed. Read references/COMPETITOR_RESEARCH.md only for real users or on request; label Confirmed/Inferred/Unknown.

<!-- MESSAGE_2_TEMPLATE_START -->
**Look** — 1) [Recommended] {name}: {mood}; best for {use}; BG {#HEX}, surface {#HEX}, text {#HEX}, accent {#HEX}; contrast {PASS/FAIL}. 2) {name}: {mood}; best for {use}; {four hex codes}. 3) {name}: {mood}; best for {use}; {four hex codes}. Reply "more" for other moods.
**Design system:** {font + type scale}; {spacing/radius/shadow}; {light/dark}; {component style}.
**Screens:** {up to six key screens/components, one line each}.
**Core:** {features in one line}.
**Optional:** 1) {extra — reason}; 2) {extra — reason} {up to five}.
**Stack:** {frontend + styling; Recommended: option}.
**Backend:** {needed/not needed + why}. Recommended: {option — two concise lines}. Alternative: {option — two concise lines}.
**Responsive + motion:** {360/768/1280 behavior}; {motion level; reduced motion respected}.
**Acceptance:** 1) {testable criterion} 2) {testable criterion} 3) {testable criterion} {up to five}.
**Creative:** {animation level}; {icon set}; {image source}; {logo direction}.
**Risk:** {biggest assumption or reason this could be wrong; confidence}.
**Competitors:** {when needed, a table with at most five lines; labels: Confirmed/Inferred/Unknown}.
Reply "ok" to build, or edit by number.
<!-- MESSAGE_2_TEMPLATE_END -->

Quality mode: if the user says don't worry about tokens, best result, or max quality, skip the saver block, allow 500 words, and build every Acceptance item in one pass with no extra rounds.

Token savers come after requirements. Append this block verbatim after Message 2 only in local Claude Code/agent on the user's own machine; never show it in claude.ai chat or hosted sandbox, or in quality mode. Once per conversation; drop it if the user answers "build"; the user may reply "ok 3". Max 45 words.

<!-- TOKEN_SAVER_BLOCK_START -->
Token savers (optional): 1) None 2) Caveman 3) RTK 4) Both - reply 'info' for details. Caveman: shorter replies (output only; can make menus terse). RTK: trims shell command output (needs a hook install; Bash only).
<!-- TOKEN_SAVER_BLOCK_END -->

"info" is excluded. Read references/TOKEN_SAVERS.md only for info or choices 2–4; label project-reported vs independently measured. For optional saver tools only, re-check the selected official docs before manual setup; if unavailable, link the official repo and give no commands from memory. Never install automatically; choice 1 needs no research.

## Replies and limits

- Ask Message 1 at most once per conversation. Only exact standalone "build" reply to it skips; the original-request verb does not. After the user answers, later build requests are decided; never restart discovery.
- "ok" builds; numbered edits build immediately, starting "Building with: ...".
- Ambiguous edits: max eight lines ending "ok?"; show one revised list. Never show more than two. After the second, apply clear edits and stop asking; unclear choices take the recommended default, named in "Building with:".
- "skip this" skips one item (its recommended default applies); "skip the rest"/"stop"/"just build it" ends planning: fill every open slot with its recommended default, start "Building with: ...", build; no further round.
- "ok"/numbered paths: max two assistant messages; free-text: three; "info" excluded. No restatements/questions; concise; browse only when useful.
- Pushback: re-check evidence and state uncertainty.

## Build contract

- Quality is non-negotiable: scaffold once, batch calls, and review targeted diffs/searches; avoid rereading unchanged files.
- Verification: never skip implementation or required checks; fix failures and rerun affected checks.
- Honor confirmed decisions; explain blockers; get approval before substitutes.
- Fit architecture to complexity; modularize multi-role/data-heavy apps; avoid monoliths/overbuilding.
- Finish core workflows before extras; every primary action works.
- Use appropriate persistence, server-side validation/authorization, database constraints, transactions and concurrency controls.
- Enforce references/DESIGN_BAR.md and all confirmed Acceptance items on the first pass; modern, clean, responsive UI; no boilerplate or lorem ipsum.
- Build role-based navigation, labeled controls, and loading, empty, and error states; each empty state has a next action. Seed realistic demo data; verify first launch; use readable localized dates/status.
- Run builds, focused tests and real main-workflow checks; never claim unrun checks.
- Flag overdue records; preserve keyboard focus; respect reduced motion.
- Backup before overwriting unreadable data; preserve original if recovery fails. Disclose local/remote/synced/backup storage.
- Final report max three lines; separate implemented from verified; note blockers/untested work.
