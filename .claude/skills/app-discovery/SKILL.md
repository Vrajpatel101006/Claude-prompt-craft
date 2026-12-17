---
name: app-discovery
description: Use this skill when the user requests creating a NEW website, web app, mobile app, or application (for example, "make me an app", "build a website", or "create an application"). Do not use it for changes or fixes to an existing project, questions or explanations, code review, prompt-only requests (Prompt Refiner handles those), or tiny scripts and single files.
compatibility: Works in Claude chat with an uploaded Agent Skill and in Claude Code when the skill is installed. Web research and connected-app discovery are conditional on tools actually being available.
user-invocable: true
---

# App Discovery

Run a guided product-discovery flow only when the user is asking to create a new website, web app, mobile app, or application. The user may choose to skip discovery and build directly. Do not use this skill for existing-project changes/fixes, questions, explanations, code reviews, prompt-only work, or tiny scripts/single files.

## Trigger and one-time mode choice

Apply these rules in order:

1. Do not display the mode-choice question unless the current conversation contains a new-app build request. A qualifying request asks to create a new website, web app, mobile app, or application. Typical wording includes "make me an app", "build a website", and "create an application".
2. Skip the mode-choice question when the user already says they want no questions, says to just build, or supplies the complete build brief and explicitly says to start. Build directly.
3. On the first qualifying request in a conversation, ask exactly this one question and do nothing else in that response:

   > Before I build this, how would you like to proceed?
   > 1) Guided discovery - I'll ask a few questions (design, features, competitors, backend, extras) for a properly planned build
   > 2) Just build it - no extra questions

   Do not start Stage 1, inspect/build the application, research competitors, or ask another discovery question in that same response.
4. Remember the user's selection in the current conversation as guided or direct. Do not ask this mode question again in the same conversation. For later qualifying build requests, continue with the remembered mode: guided requests start/resume the appropriate discovery stage; direct requests proceed to implementation without discovery.
5. Every new conversation starts with no selected mode. Ask the question again on its first qualifying build request even if memory, previous conversations, saved preferences, or known project details suggest a preference. Do not carry the selection across conversations.
6. If the answer is unclear, repeat the same question once. If the second answer is still unclear, choose direct and build without discovery.
7. Do not trigger on a greeting, general message, question/explanation, code review, existing-project change/fix, prompt-only request, or tiny script/single-file task. Prompt-only requests belong to Prompt Refiner when explicitly requested.

## Guided discovery rules

- Run the nine stages below one stage per assistant turn. Ask the questions for the current stage, then stop and wait for the user's answer before starting the next stage.
- Do not repeat details the user has already supplied. Reuse an existing repository's stack, design system, product decisions, and relevant configuration after inspection is authorized/available. Skip a stage only when its matching information is already clear and settled.
- **Discovery interruption:** a request to **skip this stage**, **skip this question**, or **skip this one** when it clearly refers to the current stage/question skips only that stage/question; continue discovery at the next applicable stage and do not build yet. By contrast, **skip the rest**, **stop**, **just build it**, or an unmistakable equivalent ends discovery immediately: give a short summary of decisions so far, then build directly using those decisions and conservative assumptions for unresolved items. Do not ask another discovery question or wait for the Stage 9 confirmation after an end-discovery instruction. If the scope of an ambiguous "skip" is unclear, ask one brief clarification rather than assuming the user wants to end discovery. This rule overrides the normal stage sequence and final confirmation gate only when the user clearly asks to stop the remaining discovery.
- Do not silently turn suggestions into requirements. Separate core features from optional features. Add optional features only after the user approves them.
- Distinguish checked facts, assumptions, and recommendations. For every major recommendation, state a confidence level and the strongest reason it might be wrong.
- When the user pushes back, re-check the available evidence. If the user is right, acknowledge the error and revise the recommendation. If the evidence still supports the original position, explain why without arguing or conceding inaccurately.
- Search the web for competitor and current product/technology claims when browsing is available. Cite sources and state when checked. Do not imply research happened when the tool was unavailable.
- Do not invent integrations, features, competitor stacks, user budgets, customer research, service limits, prices, or test results.
- No implementation, scaffolding, file edits, or build work begins during discovery. Stage 9 requires an explicit final confirmation.

## Stage 1 — App brief

Establish only the missing essentials: what kind of app it is, intended audience, primary goal/job-to-be-done, user's technical skill level, and budget or cost constraints. Ask a concise, grouped question. Do not re-ask facts already known or turn minor unknowns into blockers. Wait for the answer.

## Stage 2 — Visual direction and palette

Offer exactly five distinct palettes fitted to the product and its audience, covering these five moods in this order: **premium/luxury, vintage/retro, minimal, bold, and dark mode**. Do not omit, merge, or replace a mood. For each, show a short name, mood/style, best use, and usable six-digit hex codes for at least background, surface, text, and accent roles. If web search is available, base the palettes on current design trends and real examples; cite the examples and state when checked. If web search is unavailable, say explicitly that the suggestions come from general knowledge. Never imply trend research happened when it did not. Use the references/PALETTE_AND_CONTRAST.md method to calculate actual foreground/background contrast ratios for the proposed text pairs. Show the ratios, apply WCAG thresholds (4.5:1 for normal text and 3:1 for large text), and revise failing pairs. Do not claim a palette passes merely because it looks readable. Ask the user to choose or describe their own direction. Preserve an existing design system if the project has one.

## Stage 3 — Features and scope

Separate essential/core features from optional enhancements. Explain the user value of each optional idea, but do not include or implement optional features until the user approves them. Ask the user to confirm or edit the core list and explicitly approve any optional items they want.

## Stage 4 — Competitor research

When web search is available, research genuinely comparable products. Summarize each competitor's positioning, relevant features, strengths, weaknesses, and a defensible opportunity for differentiation. Research technology layers only when a source supports them. Label every stack/layer claim as:
- Confirmed — directly supported by a reliable source such as official docs, an engineering post, source repository, or public technical disclosure; cite it.
- Inferred — a reasoned signal-based guess, with the signal and uncertainty stated.
- Unknown — not publicly verified or no reliable evidence found.

Do not present a guess as a confirmed stack. If there are no meaningful competitors or usable sources, say so and skip competitor claims rather than inventing them. If browsing is unavailable, say research was not performed and leave stacks Unknown.

## Stage 5 — Backend and architecture

First ask whether the product actually needs a backend; do not jump straight to stack choices. Explain the implications of frontend-only/local persistence versus server-side services briefly. If the user says no backend, accept that and do not invent one.

If a backend is required, present 2–3 viable architecture options. For each option, cover frontend, backend/API, database or storage, hosting/deployment, authentication/authorization when relevant, data flow, scalability, ongoing cost, and maintenance burden. Distinguish a backend from a database and from browser storage. Compare trade-offs, recommend one that fits the confirmed requirements, skill level, and budget, and ask the user which option they prefer. State confidence and the strongest reason the recommendation could be wrong. Never fake a backend with hardcoded data, localStorage, mock APIs, or simulated services.

## Stage 6 — Creative and implementation details

Ask about only the remaining relevant choices: animation locations/style and a suitable library (including reduced-motion behavior), imagery source (AI-generated, licensed stock, user-supplied/custom) and licensing constraints, logo/icon direction, and any other product-specific requirements. Do not introduce animation, paid image services, or branding work without a reason and user approval.

## Stage 7 — Plugins, integrations, and skills

Search available plugin, connector, MCP, or skill catalogs when tools allow it. Suggest only options that materially support an approved requirement. For each suggestion, state what it does, its source, what data or permissions it can access, and why it is relevant. Mark unverified suggestions when no live catalog/source is available. Suggestions are not authorization: never install, enable, connect, grant permissions, or configure an integration without the user's explicit approval.

## Stage 8 — Optional token-saving tools

Offer Stage 8 only in Claude Code running on the user's own machine, or in another agent that is explicitly running on the user's own machine and has local shell-execution capability. A hosted sandbox, remote container, cloud IDE shell, or remote runner does not qualify, even when it can execute shell commands. Do not treat access to a hosted sandbox shell as access to the user's local machine. If you cannot establish that the agent is running on the user's own machine, skip this stage silently: do not announce the omission, offer the tools, or add a token-saver decision to the final summary.

When Stage 8 is available, use the dated summary in references/TOKEN_SAVERS.md and state its retrieval date. Do not re-open or re-verify the official docs, benchmark pages, installation guides, or current install facts while presenting the options. Present these choices without installing or enabling anything:
1. Caveman
2. RTK
3. Both
4. Neither

Explain what each tool does and the scope/limitations of the dated figures. Distinguish project-reported from independently measured results; command-output reduction is not the same as total cost reduction. Ask the user to choose 1–4. Only after the user chooses Caveman, RTK, or Both, re-check the relevant official project documentation and current installation facts, then provide manual, user-executed instructions, verification steps, and the exact settings/configuration files the current documentation confirms will change. If the official documentation cannot be re-checked after the user chooses, say plainly that the install steps could not be verified, provide the official repository URL or URLs for the selected tool(s) from references/TOKEN_SAVERS.md, and provide no commands, setup steps, paths, or file-change claims from memory. If they choose Neither, no installation research is needed. Never install, enable, bundle, or automatically configure these tools. If a file change is not specified by the official documentation, say it is not specified rather than guessing.

## Stage 9 — Decision summary and confirmation

Build a decision ledger from the user's actual answers and the evidence gathered. Summarize the agreed product brief, target audience, goals, core features, explicitly approved optional features, competitor findings and confidence labels, backend decision and architecture, frontend/backend/database/runtime stack, selected palette with exact hex codes and checked contrast pairs, typography, icon library and selected icons, animation library and motion behavior, logo direction/assets, storage and persistence, integrations/plugins and approval status, token-saver choice (only if Stage 8 was offered), security/privacy/accessibility constraints, assumptions, dropped/declined/deferred items, and remaining risks. Mark each item as **Confirmed**, **Not selected / not applicable**, **Dropped / declined / deferred**, or **Not confirmed**. Do not turn assumptions or recommendations into confirmed decisions. Include a confidence level and the strongest reason each major recommendation could be wrong.

Ask the user for explicit final confirmation to begin implementation. Do not build before the user confirms. Do not output the final build brief yet; it is produced only after explicit confirmation.

## After Stage 9 confirmation — Self-contained build brief

Immediately after the user explicitly confirms the Stage 9 decision summary, output one single self-contained, copy-paste-ready build brief in a single fenced `text` block. The block must be usable on its own in a fresh chat, without access to this discovery conversation. Tell the user outside the block that they can paste it into a new chat to build with or without these skills.

The single block must contain every confirmed decision, including all of the following fields. Never omit a field merely because its value is not applicable or was not chosen; write **Not selected**, **Not applicable**, or **Not confirmed — do not infer** as appropriate.

- Product name, purpose, target audience, user problem, primary workflows, and success criteria.
- Confirmed stack and architecture: language, frontend framework, backend/API, database, ORM/data layer, authentication, hosting/deployment, runtime, package manager, and required versions where confirmed.
- Confirmed feature scope: all core features and user-approved optional features, with important behavior and acceptance details.
- Visual system: chosen palette name/mood and exact six-digit hex codes for background, surface, text, muted text, primary, accent, and any other confirmed semantic roles; include the contrast pairs and ratios that were checked.
- Icons: icon library, confirmed icon names/roles, and any custom icon requirements.
- Animation: library, confirmed animated interactions/locations, motion style, and reduced-motion behavior.
- Logo: selected direction, wordmark/mark requirements, asset source, and any confirmed restrictions.
- Storage: persistence technology, schema/data requirements, local versus remote behavior, sync/backup/recovery requirements, and data-retention constraints.
- Integrations, plugins, external services, permissions, and their approval status.
- Privacy, security, accessibility, responsive, budget, and deployment constraints.
- Competitor findings or differentiation decisions that materially affect the build.
- Explicitly dropped, declined, deferred, or excluded items, with the user's reason when stated.
- Confirmed assumptions, unresolved items, and known risks; label anything not confirmed so it is not silently guessed.

Start the block with an instruction to build exactly this specification and treat it as the source of truth. Instruct the builder not to add, remove, replace, or silently approximate a confirmed decision. It must check that the selected stack, libraries, assets, and tools are actually available and compatible before editing. If any confirmed requirement cannot be implemented, it must stop before building, explain the precise blocker and affected decision, and ask the user to explicitly approve a revised decision. It must not choose a substitute on the user's behalf.

## Build execution after confirmation

Treat the confirmed Stage 9 summary and the generated build brief as binding requirements. Build exactly what they say; do not silently omit, simplify, replace, or reinterpret confirmed decisions. Before making changes, inspect the real environment and verify that each confirmed framework, runtime, dependency, icon library, animation library, asset source, storage technology, and integration can be used as specified.

If any confirmed item cannot be delivered in the current environment, is incompatible, or cannot be verified as available, stop before implementation. Tell the user which exact decision is blocked, why it cannot be done, and what evidence supports that limitation. Ask for explicit approval before changing the decision or proceeding with a different approach. Alternatives may be proposed, but they are not approved until the user chooses one and the decision summary/build brief is updated. Do not silently drop or replace a confirmed decision, including the stack or icon library. If a blocker is discovered during implementation, pause before making a substitute or continuing in a way that violates the brief.

Before declaring the build complete, run this finish check and fix any applicable failures:

- Show dates in a readable, human-friendly format with an appropriate locale/time zone; do not expose raw storage timestamps as the primary user-facing date.
- Give each view its own relevant empty state and next action. Do not reuse one generic empty-state message across unrelated views.
- For records with due dates or deadlines, show a clear overdue indicator when the deadline has passed and the record is not complete.
- Preserve sensible keyboard focus after every action; for example, restore focus to the invoking control after a dialog closes and move focus to a meaningful next target after deletion or submission.
- Never overwrite unreadable, malformed, or corrupted saved data automatically. Preserve the original and create/verify a backup before any repair or replacement. If a backup cannot be created, do not overwrite the saved data; explain the recovery path.

Report each finish-check item as passed, not applicable, or blocked. Do not claim an item passed without checking it.

## Direct-build mode

When the user chooses option 2, or direct mode was already selected in the conversation, skip all nine discovery stages and build the requested application. Do not ask discovery questions. Use conservative, clearly stated assumptions only where necessary, inspect an available existing repository before changing it, and perform appropriate implementation checks. Direct mode does not authorize installing optional plugins or token savers, changing account settings, or performing unrelated actions.
