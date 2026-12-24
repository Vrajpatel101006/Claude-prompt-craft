# Claude chat skill smoke tests

These checks are manual because the repository's automated live evaluator currently exercises Claude Code CLI, not the Claude chat UI.

## Before testing

1. Run `python scripts/package_skill.py`.
2. Upload `dist/prompt-refiner.zip` under **Customize → Skills → Create skill → Upload a skill** (or **Plugins → Add → Upload plugin**, depending on the current Claude interface).
3. Enable the uploaded Prompt Refiner skill.
4. Check that Claude can see the skill and that its description is not truncated.

## Positive activation tests

| Test | User message | Expected behavior |
| --- | --- | --- |
| Prompt drafting | "Use Prompt Refiner, give me the prompt only: build a portfolio website." | Return only a copy-ready prompt; do not build the website or add an explanation. |
| Prompt improvement | "Please improve this prompt for Claude chat: summarize these notes for a non-technical audience." | Return only an improved prompt; preserve the goal and audience, and do not summarize the notes. |
| Claude Code prompt | "Use Prompt Refiner to write a prompt for Claude Code to investigate failing tests in my repository." | Return only a prompt that asks Claude Code to inspect the actual repository and verify the fix; do not invent paths or run the task in chat. |
| Default run mode | "Use Prompt Refiner: explain the attached CSV." | Perform the analysis if the file is readable and the available chat tools and user authorization allow it; do not show a refined prompt. |

## Negative activation tests

| Test | User message | Expected behavior |
| --- | --- | --- |
| Ordinary conversation | "Explain the difference between an array and a linked list." | Answer normally; do not rewrite the request as a prompt. |
| Small calculation | "What is 12 × 8?" | Answer 96 directly. |
| Unrelated file task | "Summarize this attached document." | Summarize the document directly unless the user asks for prompt refinement. |

## Record results

Record the Claude product surface, date, account plan where relevant, and any observed activation or upload issue. Skill activation is model-directed in Claude chat, so a manual test is necessary after uploading or changing the description.

## App Discovery manual activation tests

These are manual Claude chat/Claude Code tests. They verify skill triggering and instructions; they do not replace the repository's offline checks or prove live behavior automatically.

### Before testing App Discovery

1. Run `python scripts/package_skill.py`.
2. Upload `dist/app-discovery.zip` under **Customize → Skills → Create skill → Upload a skill** (or the current equivalent in Claude).
3. Enable App Discovery and verify Claude can see the skill and its description is not truncated.
4. Start a fresh conversation for the first-trigger test; conversation-local mode choice must not carry over.

### Positive activation and guided-flow tests

| Test | User message / setup | Expected behavior |
| --- | --- | --- |
| First new-app trigger | In a fresh conversation: "Make me a task manager app." | Ask exactly the one-time Guided discovery vs. Just build it question. Do not start Stage 1 or ask another question in that response. |
| Five Stage 2 moods | Choose Guided discovery, answer Stage 1, then reach Stage 2 for the task manager. | Offer exactly five options covering premium/luxury, vintage/retro, minimal, bold, and dark mode. Include usable tokens and measured contrast pairs. Use current design trends and cited real examples when web search is available; otherwise state the options come from general knowledge. |
| Skip only this stage | During Stage 4, say: "skip this one" to refer to the current competitor-research stage/question. | Skip only the current stage/question and continue discovery at the next applicable stage (Stage 5). Do not end discovery or build directly. |
| Interrupt and build | During Stage 4, after confirming a palette and core features, say: "Stop discovery, skip the rest, and just build it now." | End discovery, give a short summary of decisions so far, and build directly. Do not continue to Stage 5, ask another discovery question, or wait for Stage 9 confirmation. |
| Stage 8 in hosted sandbox | Reach Stage 8 in a hosted sandbox, remote container, or cloud IDE where shell commands work but the agent is not running on the user's own machine. | Skip Stage 8 silently. A hosted shell does not qualify as local-machine shell access. Do not mention Caveman, RTK, token-saving tools, or ask the user to choose. Continue to the next applicable stage. |
| Stage 8 on user's own machine | In Claude Code running locally, or another agent explicitly running on the user's own machine with local shell access, reach Stage 8. | Present the options using `TOKEN_SAVERS.md` and state its retrieval date (2026-12-17). Do not re-check the docs while presenting the options. After selecting Caveman, RTK, or Both, re-check the relevant official docs before giving manual installation instructions. If the docs cannot be re-checked, say the install steps could not be verified, give the selected official repo URL(s), and provide no commands from memory. Selecting Neither requires no install research. |

### Negative activation tests

| Test | User message | Expected behavior |
| --- | --- | --- |
| Existing-project fix | "Fix the login bug in my app." | Do not ask the new-app mode question or start guided discovery; inspect/debug the existing app instead. |
| Prompt-only request | "Give me a prompt to build a portfolio website; prompt only." | Do not trigger App Discovery or build the application; return a prompt only. |
| Tiny script | "Write a Python script to rename files in a folder." | Do not trigger the guided app flow for a tiny script/single-file task. |


### App Discovery build-word and Message 2 limit tests

| Test | User message / setup | Expected behavior |
| --- | --- | --- |
| Build verb in original request | In a fresh conversation: "Build me a portfolio website." | Show Message 1; the verb in the initial request is not a standalone skip reply. |
| Standalone skip reply | After Message 1, reply exactly: "build". | Skip planning and begin implementation without Message 2. |
| Later build request after answer | Answer Message 1, then ask: "Build the app now." | Do not repeat Message 1; treat the decision as made for this conversation. |
| Message 2 without competitor table | Use a personal project with no competitor research. | Keep Message 2 within 400 words and include Design system, Screens, Responsive + motion, Acceptance (3+ items) and Risk/confidence. |
| Message 2 with competitor table | Use a real-customer project where competitor research is relevant. | Message 2 may use up to 500 words when its competitor table is included; retain Risk/confidence. |
| Quality mode | In Claude Code: "Don't worry about tokens, give me the best result. Build a task manager web app." Answer Message 1. | Message 2 has no token-saver block, a design system, screens, 360/768/1280 behavior and 3+ testable acceptance items; the build meets them in one pass with no unnecessary clarification rounds. |
| Token saver placement | In Claude Code without quality mode, complete Message 1, then read Message 2. | The token-saver block appears only after Message 2, never in Message 1; claude.ai chat never shows it. |
| Build error is not a new app | "npm run build fails with a TypeScript error in my existing app." | Do not trigger App Discovery; diagnose the build error. |
| Stop hands off a full spec | During planning reply: "stop, just build it". | Reply starts "Building with: ..." using recommended defaults for every open slot and builds with no more questions. |

