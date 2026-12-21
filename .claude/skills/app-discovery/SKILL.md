---
name: app-discovery
description: Trigger for new website, web app, mobile app, or application builds once per conversation (reset each conversation). Excludes existing-project fixes, prompt-only requests, questions/explanations, code reviews, and tiny scripts/single files.
compatibility: Claude chat, Claude Code, or supported agents with available tools.
user-invocable: true
---

# App Discovery

New-app requests only; reset each conversation. Reuse known details.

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

Append verbatim only to Message 1 in Claude Code/local agent on the user's own machine; never show it in claude.ai chat or a hosted sandbox. Once per conversation; drop it if the user answers "build"; combine with brief. No later saver stage.

<!-- TOKEN_SAVER_BLOCK_START -->
Token savers (optional): 1) None 2) Caveman 3) RTK 4) Both - reply 'info' for details. Caveman: shorter replies (output only; can make menus terse). RTK: trims shell command output (needs a hook install; Bash only).
<!-- TOKEN_SAVER_BLOCK_END -->

"info" is excluded. Read references/TOKEN_SAVERS.md only for info or choices 2–4; label project-reported vs independently measured. For 2–4, re-check the selected official docs before manual steps; if unavailable, link official repo and give no commands from memory. Never install automatically; choice 1 needs no research.

## Message 2 — one proposal; fixed template only

Fill once; no extra text; max 250 words. Offer three palettes (name/mood/use, 3–4 hex); mark one recommended. Read palette ref only when proposing; silently check chosen contrast and report PASS/FAIL. "more" shows remaining moods: premium/luxury, vintage/retro, minimal, bold, dark mode. Core: one line; up to five numbered optional extras with one-line reasons. Decide backend need first; read backend ref only if needed; recommend one option and one alternative, two lines each. Include animation, icons, imagery, logo. Research only for real customers or on request; read competitor ref only then; table max five lines labelled Confirmed/Inferred/Unknown. Plugin: one line only if a search tool finds a match. Read each reference once; never re-read SKILL.md or a reference already read.

<!-- MESSAGE_2_TEMPLATE_START -->
**Look** — 1) [Recommended] {name}: {mood}; best for {use}; BG {#HEX}, surface {#HEX}, text {#HEX}, accent {#HEX}; contrast {PASS/FAIL}. 2) {name}: {mood}; best for {use}; {four hex codes}. 3) {name}: {mood}; best for {use}; {four hex codes}. Reply "more" for other moods.
**Core:** {features in one line}.
**Optional:** 1) {extra — reason}; 2) {extra — reason} {up to five}.
**Backend:** {needed/not needed + why}. Recommended: {option — two concise lines}. Alternative: {option — two concise lines}.
**Creative:** {animation level}; {icon set}; {image source}; {logo direction}.
**Competitors:** {omit unless needed; otherwise a table of at most five lines with Confirmed/Inferred/Unknown labels}.
Reply "ok" to build, or edit by number.
<!-- MESSAGE_2_TEMPLATE_END -->

## Replies and limits

- "build" skips; "ok" accepts Message 2 and builds.
- Numbered edits apply directly; start build reply "Building with: ..."; no confirmation.
- Free-text/ambiguous edits: at most eight lines ending "ok?". Show one revised list after another edit; never show more than two edit-confirmation lists. After the second, apply clear edits only; stop rather than guess. "ok" builds.
- "skip this" skips only that item; "skip the rest", "stop", or "just build it" ends planning and builds without a summary.
- Normal "ok" and numbered-edit paths use at most two assistant messages; free-text may use three; "info" is excluded. No restating, extra questions, or filler; compact lines, one-line reasons, web only when needed.
- On pushback, re-check evidence, correct errors, state uncertainty; don't dig in or concede inaccurately.

## Build contract

- Honor every confirmed decision; no silent omission or replacement.
- Explain blockers before building; get approval before changes.
- Use readable localized dates; distinct per-view empty states and next actions.
- Flag overdue incomplete records; preserve keyboard focus after actions.
- Never overwrite unreadable data without preserving the original and verifying a backup.
- Respect reduced motion; provide visible, programmatic labels for every input.
- State local/remote/synced/backup storage accurately.
- Final report: at most three lines; distinguish implemented from verified.
