---
name: app-discovery
description: Use for requests to create a new website, web app, mobile app, or application. Trigger once per conversation and reset in each new conversation. Do not trigger for existing-project fixes, prompt-only requests, questions, explanations, code reviews, or tiny scripts and single-file tasks.
compatibility: Works in Claude chat, Claude Code, and supported agent environments; use only tools actually available.
user-invocable: true
---

# App Discovery

Trigger only for a new website/app request. Ask once per conversation; every new conversation resets the flow. Do not trigger for fixes to existing projects, prompt-only requests, questions/explanations, reviews, or tiny scripts. Infer known details; never ask the user to repeat them.

## Message 1 — emit template only

Use once on the first qualifying request unless the user already says "build", "just build it", or supplies a complete brief and asks to start. Fill slots from context; ask only for missing information. Output the template verbatim apart from filled slots; add no preamble or postamble. Maximum 120 words, or 150 with the optional token-saver block.

<!-- MESSAGE_1_TEMPLATE_START -->
Reply 'build' to skip planning, or answer these quickly.
1) App type/platform: {known or ask; Recommended: web app if flexible}
2) Audience: {known or ask}
3) Goal: {known or ask}
4) Skill level + budget: {known or ask}
5) Use: {real users/customers or personal; known or ask}
<!-- MESSAGE_1_TEMPLATE_END -->

Append the following block to Message 1 only in Claude Code or another agent running on the user's own machine. Never show it in claude.ai chat or a hosted sandbox. Show at most once per conversation; drop it if the user answers "build". Its answer can be combined with the brief answers. "info" gets the dated reference details in a separate reply, excluded from the two-message limit.

<!-- TOKEN_SAVER_BLOCK_START -->
Token savers (optional): 1) None 2) Caveman 3) RTK 4) Both - reply 'info' for details. Caveman: shorter replies (output only; can make menus terse). RTK: trims shell command output (needs a hook install; Bash only).
<!-- TOKEN_SAVER_BLOCK_END -->

Read `references/TOKEN_SAVERS.md` only for "info" or after choice 2, 3, or 4. On "info", show the dated figures and distinguish project-reported from independently measured. For 2/3/4, re-check the selected official docs before giving manual installation steps for the user to run. If re-checking fails, say so, give the official repo URL, and provide no commands from memory. Never install automatically. Choice 1 needs no reference or install research.

## Message 2 — one proposal; emit template only

After the brief answers, output one proposal using this template, no preamble or postamble. Infer supplied details. Keep the expanded message at 250 words or fewer. Use three fitted palettes, each with a name, 3–4 hex codes, mood, and best use; mark one recommended. Read `references/PALETTE_AND_CONTRAST.md` only when proposing palettes. Check contrast silently for the chosen palette and report PASS/FAIL. Show "more" as the way to see remaining moods among premium/luxury, vintage/retro, minimal, bold, and dark mode. State core features in one line and no more than five numbered optional extras, each with a one-line reason. Decide first whether a backend is needed. Read `references/BACKEND_OPTIONS.md` only when one is needed; recommend one option and one alternative, two concise lines each. Include animation level, icon set, imagery, and logo defaults. Research competitors only for real users/customers or when asked; read `references/COMPETITOR_RESEARCH.md` only then and use a table of five lines or fewer labeled Confirmed, Inferred, or Unknown. A plugin suggestion is one line only when a search tool exists and finds a relevant result.

<!-- MESSAGE_2_TEMPLATE_START -->
**Look** — 1) [Recommended] {palette name}: {mood}; best for {use}; BG {#HEX}, surface {#HEX}, text {#HEX}, accent {#HEX}; contrast: {PASS/FAIL}. 2) {palette name}: {mood}; best for {use}; {four hex codes}. 3) {palette name}: {mood}; best for {use}; {four hex codes}. Reply "more" for the other moods.
**Core:** {all core features in one line}.
**Optional:** 1) {extra — reason} 2) {extra — reason} {up to five}.
**Backend:** {needed/not needed and why}. Recommended: {option — two concise lines}. Alternative: {option — two concise lines}.
**Creative:** {animation level}; {icon set}; {image source}; {logo direction}.
**Competitors:** {omit unless research is required; otherwise compact table with at most five lines and Confirmed/Inferred/Unknown labels}.
Reply "ok" to build, or edit by number.
<!-- MESSAGE_2_TEMPLATE_END -->

## Replies and message limits

- "build" skips planning and starts implementation; no token-saver block is shown after this answer. "ok" accepts Message 2 and starts building immediately.
- A clear numbered edit (for example, "palette 2, add 3 and 5, drop research") is applied directly; begin the build response with one line: "Building with: ..." summarizing decisions. Do not ask for confirmation.
- A free-text or ambiguous edit gets one compact list of at most eight lines, ending "ok?". On another edit, show the revised list once more. Never show more than two edit-confirmation lists; after the second, apply only clear edits and stop rather than guess about any ambiguity. "ok" after a list starts building.
- "skip this" skips only that item. "skip the rest", "stop", or "just build it" ends planning and builds from confirmed choices; do not add a summary stage.
- Normal "ok" and numbered-edit paths use at most two assistant messages before building. A free-text edit may use three; "info" replies are excluded. Do not restate answers, add questions outside the five Message 1 fields, or add filler. Keep reasons to one line, use compact lines/tables, and browse only when needed.
- Re-check evidence when challenged. If the evidence shows an error, acknowledge and revise; if uncertainty remains, say so. Do not cave to pressure or defend a recommendation stubbornly.

## Build contract

- Honor every confirmed decision; never silently omit, replace, or approximate it.
- If a confirmed decision cannot be implemented or verified as available, explain the precise blocker before building and get explicit approval for a change.
- Show dates in readable, human-friendly formats with an appropriate locale and time zone.
- Give every view its own relevant empty state and next action.
- Show an overdue indicator for incomplete records past their deadline.
- Preserve sensible keyboard focus after actions.
- Never overwrite unreadable saved data without preserving the original and creating/verifying a backup first.
- Respect reduced-motion preferences.
- Give every input a visible, programmatic label.
- State honestly whether storage is local, remote, synced, or backed up.
- Final report: at most three lines; distinguish implemented from actually verified.
