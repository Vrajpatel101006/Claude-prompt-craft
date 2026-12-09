# Video Study Notes: Practical Prompting for Claude Code

**Video:** [Watch on YouTube](https://www.youtube.com/watch?v=XFYUKBPfUMw)  
**Duration shown by transcript source:** approximately 27:52  
**Transcript reference:** [PandaRecord transcript](https://www.pandarecord.com/t/XFYUKBPfUMw)

These are paraphrased study notes based on the talk, not a verbatim transcript.

## Main message

Claude Code is best treated as an agentic teammate, not merely an autocomplete box. Users can describe outcomes in ordinary language; the agent can explore a codebase, use tools, make changes, and check the result. The user's job is to provide the intent, context, constraints, and the right amount of direction.

## Timestamped takeaways

| Approx. time | Idea | Practical lesson |
| --- | --- | --- |
| [1:11–2:07](https://www.youtube.com/watch?v=XFYUKBPfUMw&t=71s) | Claude Code is agentic and works alongside existing IDEs, terminals, local/remote environments. | Think in terms of delegating tasks and outcomes, not asking for line completion. |
| [3:59–7:37](https://www.youtube.com/watch?v=XFYUKBPfUMw&t=239s) | Start with codebase Q&A. Ask how code is used, why an API looks unusual, what Git history says, or what work was shipped. | Learn the boundary of what the agent can discover before asking it to make broad changes. |
| [7:39–9:05](https://www.youtube.com/watch?v=XFYUKBPfUMw&t=459s) | Move from Q&A to editing; for large features, ask for exploration and a plan before code changes. | A plan-first checkpoint is useful when scope or architecture is significant. |
| [9:10–9:37](https://www.youtube.com/watch?v=XFYUKBPfUMw&t=550s) | A natural-language request such as a commit/push workflow can be enough when the repo conventions are discoverable. | Do not over-specify routine implementation steps when the agent can inspect the project. |
| [9:43–10:40](https://www.youtube.com/watch?v=XFYUKBPfUMw&t=583s) | Give Claude access to team tools and explain how custom CLI tools or MCP servers are used. | Describe tool purpose, conventions, and boundaries; do not assume an unavailable tool exists. |
| [10:47–11:59](https://www.youtube.com/watch?v=XFYUKBPfUMw&t=647s) | Explore, plan, approve, implement, then give the agent a way to test or inspect its output and iterate. | Verification closes the loop and often improves quality more than adding more words to the initial prompt. |
| [12:03–15:20](https://www.youtube.com/watch?v=XFYUKBPfUMw&t=723s) | Add context through `CLAUDE.md`, nested instructions, commands, and other configuration. Keep always-loaded context short. The speaker explicitly mentions using a prompt improver around 15:08. | Improve the prompt and decide where instructions belong: always loaded, on demand, shared with a team, or personal. |
| [16:40–17:59](https://www.youtube.com/watch?v=XFYUKBPfUMw&t=1000s) | Configure permissions, MCP, and shared project context intentionally. | Reusable knowledge and permissions belong in project configuration, not repeated in every user prompt. |
| [18:32–20:11](https://www.youtube.com/watch?v=XFYUKBPfUMw&t=1112s) | Terminal controls support approving edits, remembering guidance, running shell commands, mentioning files, and interrupting work. | Use interactive controls to steer the agent; permissions remain an important safety boundary. |
| [20:50–22:02](https://www.youtube.com/watch?v=XFYUKBPfUMw&t=1250s) | `claude -p` can be used non-interactively, including structured output and piping command results into Claude. | Claude can be integrated into scripts and Unix-style workflows when the environment is configured. |
| [22:23–23:01](https://www.youtube.com/watch?v=XFYUKBPfUMw&t=1343s) | Advanced users run multiple Claude sessions, checkouts, or Git worktrees in parallel. | Parallelize independent work only when tasks can be isolated and reviewed safely. |
| 24:03 onward | The Q&A discusses the difficulty of making shell-command execution safe and balancing approval friction with system safety. | Do not solve convenience problems by blindly disabling permission checks. |

## What this project adds

The video gives practical experience-based advice. This repository turns those ideas into a repeatable framework:

1. A prompt anatomy that works for both coding and non-coding requests.
2. A task classifier so the amount of detail matches the job.
3. Clear rules for assumptions, scope, approval, and verification.
4. A reusable Claude Code skill that rewrites prompts consistently.
5. Evaluation examples for checking whether the skill preserves intent and avoids over-prompting.

## Cross-checking against current documentation

The video's main themes align with Anthropic's published guidance: be clear and direct, add relevant context, use examples when they help, structure complex instructions, and verify important work. Current Claude Code docs also describe the gather-context / take-action / verify loop and recommend skills for repeatable on-demand workflows.

- [Anthropic prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Claude Code power-user tips](https://support.claude.com/en/articles/14554000-claude-code-power-user-tips)
