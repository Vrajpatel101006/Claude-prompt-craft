---
name: app-discovery
description: Use for new website, web app, mobile app, or application builds. Trigger once per conversation; reset each new conversation. Do not trigger for existing-project fixes, prompt-only requests, questions/explanations, code reviews, or tiny scripts and single-file tasks.
compatibility: Works in Claude chat, Claude Code, and supported agents; use only available tools.
user-invocable: true
---

# App Discovery

Trigger only for a new app request; reset each conversation. Reuse known details. Never trigger for fixes, prompt-only requests, questions, reviews, or tiny scripts.

## Message 1 — fixed template only

Use once unless user says build or gave a complete brief. Infer known slots; ask only missing fields. Emit template only; max 120 words, or 150 with saver.

<!-- MESSAGE_1_TEMPLATE_START -->
Reply 'build' to skip planning, or answer these quickly.
1) App type/platform: {known or ask; Recommended: web app if flexible}
2) Audience: {known or ask}
3) Goal: {known or ask}
4) Skill level + budget: {known or ask}
5) Use: {real users/customers or personal; known or ask}
<!-- MESSAGE_1_TEMPLATE_END -->

Append this exact block only in Claude Code or another agent on the user's own machine; never in claude.ai chat or a hosted sandbox. Once per conversation; drop it if the user answers "build". Combine its answer with the brief.

<!-- TOKEN_SAVER_BLOCK_START -->
Token savers (optional): 1) None 2) Caveman 3) RTK 4) Both - reply 'info' for details. Caveman: shorter replies (output only; can make menus terse). RTK: trims shell command output (needs a hook install; Bash only).
<!-- TOKEN_SAVER_BLOCK_END -->

"info" is a separate reply, excluded from the message limit; read references/TOKEN_SAVERS.md only for info or choice 2/3/4. Label figures project-reported or independently measured. For 2/3/4, re-check official docs before manual user-run steps; if unavailable, link the official repo and give no commands from memory. Never install automatically. Choice 1 needs no research.

## Message 2 — one proposal; fixed template only

Fill once; no pre/postamble; max 250 words. Offer three fitted palettes (name, mood, best use, 3–4 hex codes); mark one recommended. Read references/PALETTE_AND_CONTRAST.md only for palettes; silently check chosen contrast and report PASS/FAIL. "more" reveals remaining moods among premium/luxury, vintage/retro, minimal, bold, dark mode. Put core features on one line; add up to five numbered optional extras with one-line reasons. Decide backend need first; read references/BACKEND_OPTIONS.md only if needed; recommend one option and one alternative, two lines each. Include animation, icons, imagery, logo. Research only for real users/customers or when asked; read references/COMPETITOR_RESEARCH.md only then; table max five lines, labels Confirmed/Inferred/Unknown. Suggest a plugin in one line only when a search tool finds a match. Read each reference once per conversation; never re-read SKILL.md or a reference already read.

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

- "build" skips planning; "ok" accepts Message 2 and builds.
- Apply numbered edits directly; start build reply "Building with: ..."; no confirmation.
- Free-text/ambiguous edits: at most eight lines ending "ok?". Show one revised list after another edit; never show more than two edit-confirmation lists. After the second, apply clear edits only; stop rather than guess. "ok" builds.
- "skip this" skips only that item; "skip the rest", "stop", or "just build it" builds without a summary.
- Normal "ok" and numbered-edit paths use at most two assistant messages; free-text edits may use three; "info" is excluded. Do not restate answers or ask beyond Message 1's five fields. Use compact lines, one-line reasons, web only when needed.
- On pushback, re-check evidence, correct errors, state uncertainty, and do not dig in or concede inaccurately.

## Build contract

- Honor confirmed decisions; never silently omit or replace them.
- Explain blockers before building; get approval before changing confirmed decisions.
- Use readable, localized dates; every view needs a distinct empty state and next action.
- Show overdue status for incomplete, past-deadline records; preserve keyboard focus after actions.
- Never overwrite unreadable data without preserving the original and verifying a backup.
- Respect reduced motion; give inputs visible, programmatic labels.
- State honestly whether storage is local, remote, synced, or backed up.
- Final report: at most three lines; distinguish implemented from verified.
