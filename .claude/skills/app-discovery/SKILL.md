---
name: app-discovery
description: Use for requests to create a new website, web app, mobile app, or application. Trigger once per conversation and reset in each new conversation. Do not trigger for existing-project fixes, prompt-only requests, questions, explanations, code reviews, or tiny scripts and single-file tasks.
compatibility: Works in Claude chat, Claude Code, and supported agent environments; use only tools actually available.
user-invocable: true
---

# App Discovery

Trigger only for a new website/app request. Ask once per conversation; reset each new conversation. Never trigger for existing-project fixes, prompt-only requests, questions, explanations, reviews, or tiny scripts. Reuse known details.

## Message 1 — fixed template only

Use once unless the user already says build or supplies a complete brief and asks to start. Fill known slots, ask only what is missing, and add no other text. Limit: 120 words; 150 with saver block.

<!-- MESSAGE_1_TEMPLATE_START -->
Reply 'build' to skip planning, or answer these quickly.
1) App type/platform: {known or ask; Recommended: web app if flexible}
2) Audience: {known or ask}
3) Goal: {known or ask}
4) Skill level + budget: {known or ask}
5) Use: {real users/customers or personal; known or ask}
<!-- MESSAGE_1_TEMPLATE_END -->

Append this exact block to Message 1 only for Claude Code or an agent on the user's own machine; never show in claude.ai chat or a hosted sandbox. Show once per conversation, omit after answer build, and combine its choice with the brief. "info" is a separate reply excluded from the message limit.

<!-- TOKEN_SAVER_BLOCK_START -->
Token savers (optional): 1) None 2) Caveman 3) RTK 4) Both - reply 'info' for details. Caveman: shorter replies (output only; can make menus terse). RTK: trims shell command output (needs a hook install; Bash only).
<!-- TOKEN_SAVER_BLOCK_END -->

Read references/TOKEN_SAVERS.md only for "info" or choice 2/3/4. Re-check selected official docs before giving manual user-run steps. If unavailable, say so, link the official repo, and give no commands from memory. Never install automatically; choice 1 needs no research.

## Message 2 — one proposal; fixed template only

Fill once, no preamble/postamble, maximum 250 words. Show three fitted palettes with name, mood, best use, 3–4 hex codes, and one recommendation. Read references/PALETTE_AND_CONTRAST.md only when proposing palettes; check chosen contrast silently and report PASS/FAIL. "more" reveals remaining moods among premium/luxury, vintage/retro, minimal, bold, dark mode. Put core features on one line and up to five numbered optional extras with one-line reasons. Decide backend need first; read references/BACKEND_OPTIONS.md only if needed; give one recommendation and one alternative, two concise lines each. Include animation level, icons, imagery, and logo. Research only for real customers or when asked; read references/COMPETITOR_RESEARCH.md only then; table max five lines with Confirmed/Inferred/Unknown labels. Suggest a plugin in one line only when a search tool finds a relevant match.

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

- "build" skips planning; "ok" accepts Message 2 and builds immediately.
- Apply clear numbered edits directly; start the build response with "Building with: ..." and do not confirm.
- For free-text/ambiguous edits, show at most eight lines ending "ok?". On another edit, show the revised list once more; never exceed two lists. After the second, apply only clear edits and stop rather than guess. "ok" builds.
- "skip this" skips only that item; "skip the rest", "stop", or "just build it" ends planning and builds without a summary stage.
- Normal "ok" and numbered-edit paths use at most two assistant messages; free-text edits may use three; "info" is excluded. Do not restate answers or ask outside Message 1's five fields. Use compact lines, one-line reasons, and web search only when needed.
- On pushback, re-check evidence, correct errors, state uncertainty, and do not dig in or concede inaccurately.

## Build contract

- Honor every confirmed decision exactly; never silently omit or replace it.
- Explain unavailable/infeasible decisions before building; get approval before changing them.
- Use readable, localized dates.
- Give each view a distinct empty state and next action.
- Show overdue status for incomplete, past-deadline records.
- Preserve sensible keyboard focus after actions.
- Never overwrite unreadable data without preserving the original and verifying a backup.
- Respect reduced motion; give every input a visible, programmatic label.
- State honestly whether storage is local, remote, synced, or backed up.
- Final report: at most three lines; distinguish implemented from verified.
