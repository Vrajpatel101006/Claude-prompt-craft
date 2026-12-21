---
name: app-discovery
description: Use for requests to create a new website, web app, mobile app, or application. Trigger once per conversation and reset in each new conversation. Do not trigger for existing-project fixes, prompt-only requests, questions, explanations, code reviews, or tiny scripts and single-file tasks.
compatibility: Works in Claude chat, Claude Code, and supported agent environments; use only tools actually available.
user-invocable: true
---

# App Discovery

Trigger only for a new website/app request. Ask once per conversation; reset in each new conversation. Never trigger for existing-project fixes, prompt-only requests, questions, explanations, reviews, or tiny scripts. Reuse known details; never ask users to repeat them.

## Message 1 — fixed template only

Use once unless the user already says build/just build it or provides a complete brief and asks to start. Fill known slots; ask only for missing information. Add no other text. Limit: 120 words, or 150 with the optional local-only block.

<!-- MESSAGE_1_TEMPLATE_START -->
Reply 'build' to skip planning, or answer these quickly.
1) App type/platform: {known or ask; Recommended: web app if flexible}
2) Audience: {known or ask}
3) Goal: {known or ask}
4) Skill level + budget: {known or ask}
5) Use: {real users/customers or personal; known or ask}
<!-- MESSAGE_1_TEMPLATE_END -->

Append this exact block to Message 1 only in Claude Code or another agent running on the user's own machine. Never show it in claude.ai chat or a hosted sandbox. Show at most once per conversation; omit it after the user answers build. Combine its answer with the brief. "info" gives the dated reference details in a separate reply, excluded from the two-message limit.

<!-- TOKEN_SAVER_BLOCK_START -->
Token savers (optional): 1) None 2) Caveman 3) RTK 4) Both - reply 'info' for details. Caveman: shorter replies (output only; can make menus terse). RTK: trims shell command output (needs a hook install; Bash only).
<!-- TOKEN_SAVER_BLOCK_END -->

Read references/TOKEN_SAVERS.md only for "info" or after choice 2, 3, or 4. For 2/3/4, re-check selected official docs before giving manual steps for the user to run. If re-checking fails, say so, give the official repo URL, and provide no commands from memory. Never install automatically. Choice 1 needs no install research.

## Message 2 — one proposal; fixed template only

After brief answers, fill this template with a single proposal; add no preamble or postamble. Keep the completed message within 250 words. Show three fitted palettes, each named with mood, best use, and 3–4 hex codes; mark one recommended. Read references/PALETTE_AND_CONTRAST.md only when proposing palettes. Check the chosen palette's contrast silently and report PASS/FAIL. "more" shows remaining moods from premium/luxury, vintage/retro, minimal, bold, dark mode. Give core features in one line and up to five numbered optional extras with one-line reasons. Decide first whether a backend is needed; read references/BACKEND_OPTIONS.md only when one is needed, and give one recommendation plus one alternative in two concise lines each. Include animation level, icon set, imagery, and logo. Research competitors only for real users/customers or when asked; read references/COMPETITOR_RESEARCH.md only then, with a table of five lines or fewer labeled Confirmed/Inferred/Unknown. Suggest a plugin in one line only when a search tool finds a relevant result.

<!-- MESSAGE_2_TEMPLATE_START -->
**Look** — 1) [Recommended] {palette name}: {mood}; best for {use}; BG {#HEX}, surface {#HEX}, text {#HEX}, accent {#HEX}; contrast {PASS/FAIL}. 2) {palette name}: {mood}; best for {use}; {four hex codes}. 3) {palette name}: {mood}; best for {use}; {four hex codes}. Reply "more" for other moods.
**Core:** {features in one line}.
**Optional:** 1) {extra — reason} 2) {extra — reason} {up to five}.
**Backend:** {needed/not needed and why}. Recommended: {option — two concise lines}. Alternative: {option — two concise lines}.
**Creative:** {animation level}; {icon set}; {image source}; {logo direction}.
**Competitors:** {omit unless required; otherwise a table of at most five lines with Confirmed/Inferred/Unknown labels}.
Reply "ok" to build, or edit by number.
<!-- MESSAGE_2_TEMPLATE_END -->

## Replies and limits

- "build" skips planning; "ok" accepts Message 2 and builds immediately.
- Apply a clear numbered edit directly; begin the build reply with "Building with: ..." summarizing decisions. Do not confirm again.
- For free-text/ambiguous edits, show one list of at most eight lines ending "ok?". If edited again, show the revised list once more. Never show more than two such lists; after the second, apply only clear edits and stop rather than guess about ambiguity. "ok" after a list builds.
- "skip this" skips only that item. "skip the rest", "stop", or "just build it" ends planning and builds; no summary stage.
- "ok" and numbered-edit paths use at most two assistant messages before building. Free-text edits may use three; "info" is excluded. Do not restate answers or add questions beyond the five Message 1 fields. Use compact lines/tables, one-line reasons, and web search only when needed.
- On pushback, re-check evidence; correct errors, state uncertainty, and do not dig in or concede inaccurately.

## Build contract

- Honor every confirmed decision; never silently omit, replace, or approximate it.
- If any confirmed decision is unavailable or infeasible, explain the precise blocker before building and get approval for a change.
- Use readable dates with an appropriate locale and time zone.
- Give each view its own empty state and next action.
- Show overdue status for incomplete records past their deadline.
- Preserve sensible keyboard focus after actions.
- Never overwrite unreadable saved data without preserving the original and verifying a backup.
- Respect reduced-motion preferences and give every input a visible, programmatic label.
- State honestly whether storage is local, remote, synced, or backed up.
- Final report: at most three lines; separate implemented from actually verified.
