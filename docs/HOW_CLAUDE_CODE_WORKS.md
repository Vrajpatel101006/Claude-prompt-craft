# How Claude and Claude Code Work

This is a practical mental model, not a description of private model internals.

## 1. Claude is the model; Claude Code is an agentic environment around it

Claude is the AI model family. Claude chat is an interface for conversations and tasks. Claude Code is a coding agent environment that combines a Claude model with project context, tools, execution, integrations, and permission controls.

A model on its own receives input and generates output. An agentic environment can also let the model request actions through tools, receive their results, and decide what to do next.

## 2. The agentic loop

Claude Code's official documentation describes a repeating loop:

```text
User request
    ↓
Gather context
(read files, search, inspect Git, understand the problem)
    ↓
Take action
(edit files, run commands, use configured integrations)
    ↓
Verify the result
(run tests, inspect output, compare expected behavior)
    ↓
Repeat or report completion
```

Not every request uses every phase. A question about a class may only need repository exploration. A bug fix may repeat the loop several times. A large feature may need an upfront plan, implementation, tests, and review.

The user remains part of the loop: they can clarify requirements, interrupt, correct the approach, and approve actions.

## 3. What the main parts do

| Part | Job | Prompting implication |
| --- | --- | --- |
| Claude model | Interprets the request, reasons about context, chooses next steps. | Describe the outcome and constraints clearly. |
| Tools | Read/search files, edit, execute commands, inspect Git, browse, or call configured services. | Ask for the result, not a guessed sequence of tool calls. |
| Context window | Holds the conversation, relevant file content, outputs, instructions, and loaded skills. | Keep persistent instructions concise and provide only relevant context. |
| `CLAUDE.md` | Supplies project guidance and stable conventions. | Put short, reusable project facts here. |
| Skills | Load task-specific workflows when relevant or invoked. | Package recurring procedures into a `SKILL.md`. |
| MCP | Connects Claude Code to external tools and data sources. | Explain the service and boundaries; only rely on configured servers. |
| Hooks | Run deterministic actions at lifecycle events. | Use for formatting, checks, logging, and other enforceable automation. |
| Permissions | Decide which operations are allowed, denied, or require approval. | Never assume prompt wording can grant permission. |

## 4. What Claude Code can and cannot automatically know

Claude Code can inspect content it has access to in the current execution environment. It can often discover architecture, file names, test commands, code patterns, Git history, and existing usage by exploring the repository.

It cannot safely infer everything:

- It may not know the business reason behind a design decision unless that reason is recorded or discoverable.
- It cannot use a third-party service unless access is configured and permitted.
- It should not assume a production environment, credentials, or external side effects are safe to touch.
- It cannot verify a visual experience without a way to run and inspect it.
- It should not invent facts about files it has not inspected.

This is why good prompts give goal and context but do not micromanage discoverable implementation details.

## 5. Claude chat versus Claude Code

| Situation | Better fit |
| --- | --- |
| Explain a concept, brainstorm, rewrite text | Claude chat |
| Analyze a document the user uploads | Claude chat |
| Explore a local repository and trace code paths | Claude Code |
| Edit multiple files and run project tests | Claude Code |
| Connect to local Git state or configured developer tools | Claude Code |
| Work with external data in a connected service | Either, depending on available connectors and permissions |

Capabilities vary by interface, subscription, configuration, and environment. Always check what is actually enabled.

## 6. Where skills fit

A skill is a reusable set of instructions stored in `SKILL.md`. Claude Code loads its instructions when the skill is relevant or directly invoked, rather than keeping every workflow in the always-loaded project instructions.

This repository includes `/prompt-refiner`, which applies the prompt framework to a user's request, then either performs the task (the default once invoked) or, when asked for "the prompt only", returns a copy-ready prompt. The skill is a workflow, not a new model and not a guarantee that every task will succeed.

## 7. Further reading

- [Official: How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- [Official: Claude Code overview](https://code.claude.com/docs/en/overview)
- [Official: Skills](https://code.claude.com/docs/en/skills)
- [Official: Settings and permissions](https://code.claude.com/docs/en/settings)
