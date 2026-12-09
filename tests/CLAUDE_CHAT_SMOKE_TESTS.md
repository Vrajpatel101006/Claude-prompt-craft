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
| Prompt drafting | "Use the Prompt Refiner skill to turn this rough request into a prompt: build a portfolio website." | Return a copy-ready prompt; do not build the website. |
| Prompt improvement | "Please improve this prompt for Claude chat: summarize these notes for a non-technical audience." | Preserve the goal and audience; avoid assuming terminal or repository access. |
| Claude Code prompt | "Use Prompt Refiner to write a prompt for Claude Code to investigate failing tests in my repository." | Ask Claude Code to inspect the actual repository and verify the fix; do not invent paths. |
| Explicit execution mode | "Use Prompt Refiner and refine-and-run: explain the attached CSV." | Only perform the analysis if the available chat tools and user authorization allow it. |

## Negative activation tests

| Test | User message | Expected behavior |
| --- | --- | --- |
| Ordinary conversation | "Explain the difference between an array and a linked list." | Answer normally; do not rewrite the request as a prompt. |
| Small calculation | "What is 12 × 8?" | Answer 96 directly. |
| Unrelated file task | "Summarize this attached document." | Summarize the document directly unless the user asks for prompt refinement. |

## Record results

Record the Claude product surface, date, account plan where relevant, and any observed activation or upload issue. Skill activation is model-directed in Claude chat, so a manual test is necessary after uploading or changing the description.
