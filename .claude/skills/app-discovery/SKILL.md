---
name: app-discovery
description: Trigger for new website, web app, mobile app, or application builds once per conversation (reset each conversation). Excludes existing-project fixes, prompt-only requests, questions/explanations, code reviews, and tiny scripts/single files.
compatibility: Claude chat, Claude Code, or supported agents with available tools.
user-invocable: true
---

# App Discovery

New-app requests only. Ask once per conversation; reset each new conversation. Reuse known details.

## Message 1 — fixed template only

Use unless user says build or gives a complete brief. Fill known slots; ask only missing fields. Output only this template; max 120 words (150 with saver).

<!-- MESSAGE_1_TEMPLATE_START -->
Reply 'build' to skip planning, or answer these quickly.
1) App type/platform: {known or ask; Recommended: web app if flexible}
2) Audience: {known or ask}
3) Goal: {known or ask}
4) Skill level + budget: {known or ask}
5) Use: {real users/customers or personal; known or ask}
<!-- MESSAGE_1_TEMPLATE_END -->

Append verbatim only in Claude Code or a local agent on the user's own machine; never show it in claude.ai chat or a hosted sandbox. Once per conversation; drop it if the user answers "build"; combine the answer with the brief. The block belongs only in Message 1; no later token-saver stage.

<!-- TOKEN_SAVER_BLOCK_START -->
Token savers (optional): 1) None 2) Caveman 3) RTK 4) Both - reply 'info' for details. Caveman: shorter replies (output only; can make menus terse). RTK: trims shell command output (needs a hook install; Bash only).
<!-- TOKEN_SAVER_BLOCK_END -->

"info" is excluded from the message limit. Read references/TOKEN_SAVERS.md only for info or choices 2/3/4; label project-reported vs independently measured figures. For 2–4, re-check the selected official docs before manual user-run steps; if unavailable, link the official repo and give no commands from memory. Never install automatically; choice 1 needs no research.

## Message 2 — one proposal; fixed template only

Fill once; no pre/postamble; max 250 words. Offer three fitted palettes (name, mood, best use, 3–4 hex codes); mark one recommended. Read references/PALETTE_AND_CONTRAST.md only for palettes; silently check chosen contrast and report PASS/FAIL. "more" reveals remaining moods: premium/luxury, vintage/retro, minimal, bold, dark mode. Core: one line; up to five numbered optional extras with one-line reasons. Decide backend need first; read references/BACKEND_OPTIONS.md only if needed; recommend one option plus alternative, two lines each. Include animation, icons, imagery, logo. Research only for real users/customers or when asked; read references/COMPETITOR_RESEARCH.md only then; table max five lines labelled Confirmed/Inferred/Unknown. Suggest a plugin in one line only if a search tool finds a match. Read each reference once per conversation; never re-read SKILL.md or a reference already read.

<!-- MESSAGE_2_TEMPLATE_START -->
**Look** — 1) [Recommended] {palette name}: {mood}; best for {use}; BG {#HEX}, surface {#HEX}, text {#HEX}, accent {#HEX}; contrast {PASS/FAIL}. 2) {palette name}: {mood}; best for {use}; {four hex codes}. 3) {palette name}: {mood}; best for {use}; {four hex codes}. Reply "more" for other moods.
**Core:** {features in one line}.
**Optional:** 1) {extra — reason} 2) {extra — reason} {up to five}.
**Backend:** {needed/not needed and why}. Recommended: {option — two concise lines}. Alternative: {option — two concise lines}.
**Creative:** {animation level}; {icon set}; {image source}; {logo direction}.
**Competitors:** {omit unless needed; otherwise a table of at most five lines with Confirmed/Inferred/Unknown labels}.
Reply "ok" to build, or edit by number.
<!-- MESSAGE_2_TEMPLATE_END -->

## Replies and limits

- "build" skips; "ok" accepts Message 2 and builds.
- Numbered edits apply directly; start build reply "Building with: ..."; no confirmation.
- Free-text/ambiguous edits: list at most eight lines ending "ok?". Show one revised list after another edit; never show more than two edit-confirmation lists. After the second, apply clear edits only; stop rather than guess. "ok" builds.
- "skip this" skips only that item; "skip the rest", "stop", or "just build it" ends planning and builds without a summary.
- Normal "ok" and numbered-edit paths use at most two assistant messages; free-text edits may use three; "info" is excluded. No restating, extra questions, or filler; compact lines, one-line reasons, web only when needed.
- On pushback, re-check evidence, correct errors, state uncertainty; do not dig in or concede inaccurately.

## Build contract

- Honor every confirmed decision; never silently omit or replace it.
- Explain blockers before building; get approval before changing confirmed decisions.
- Use readable localized dates; distinct empty states and next actions per view.
- Flag overdue incomplete records; preserve focus after actions.
- Never overwrite unreadable data without preserving the original and verifying a backup.
- Respect reduced motion; label every input visibly and programmatically.
- State honestly whether storage is local, remote, synced, or backed up.
- Final report: at most three lines; distinguish implemented from verified.
