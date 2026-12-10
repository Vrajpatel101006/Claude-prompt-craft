# A Practical Guide to Prompting Claude and Claude Code

**Version:** 1.0  
**Last reviewed:** 9 December 2026

## 1. The principle: describe the result, not every keystroke

A good prompt gives Claude enough information to make good decisions while leaving room for it to use its capabilities. It is not a contest to write the longest prompt.

Think of Claude as a capable teammate who has not automatically learned your project, preferences, constraints, or definition of done. State the things that materially affect the result. Do not spend tokens explaining details Claude can safely discover for itself.

A useful test from Anthropic's prompting guidance is: could a colleague with little context understand what you expect from this instruction? If not, improve the prompt.

## 2. Understand which Claude you are prompting

### Claude chat

Use Claude chat for explanations, brainstorming, writing, summarization, analysis, and tasks involving content you provide or connected tools you enable. Unless a connector or upload makes it available, do not assume chat can inspect files on your computer.

### Claude Code

Claude Code is an agentic environment around a Claude model. Depending on the environment and permissions, it can inspect a project, search files, edit files, run terminal commands and tests, use Git, browse documentation, and connect to external tools.

The model is responsible for interpreting the task and deciding what to do; the Claude Code harness supplies tools, context, and permission boundaries. Therefore, prompts should usually specify the intended outcome and constraints—not a rigid sequence of tool calls.

### Why the distinction changes a prompt

Weak: `Fix the bug in my project.`

Better for Claude chat: `Here is the relevant code and error. Find the likely cause, explain the fix, and show the corrected code. Do not assume access to other project files.`

Better for Claude Code: `Investigate the failing login flow in this repository, identify the root cause, make the smallest appropriate fix, and run the relevant tests. Follow existing project patterns.`

The second Claude Code prompt delegates repository discovery to the agent. It does not invent file names or tell Claude to use a tool it already knows how to use.

## 3. The prompt anatomy

Not every prompt needs every section. Select only the parts that improve the task.

| Element | What to specify | Useful question |
| --- | --- | --- |
| **Outcome** | The result you actually want. | What should exist or be true when finished? |
| **Context** | Why this matters; what Claude needs to know. | What would a new teammate not know? |
| **Inputs / sources** | Files, links, data, examples, or the relevant project area. | What information should Claude use? |
| **Scope** | What is included and what is out of scope. | What should not change? |
| **Constraints** | Technical, business, style, budget, time, or compatibility limits. | What must the solution respect? |
| **Workflow / autonomy** | Whether to answer, investigate, plan, implement, or ask first. | How much authority should Claude take? |
| **Success criteria** | Observable conditions that define a good result. | How will we know it worked? |
| **Deliverable format** | The expected shape of the answer or artifact. | What should the final response contain? |
| **Verification** | Tests, checks, references, review, or visual inspection. | How can the result be checked? |

A practical prompt often contains just four essentials: **goal + relevant context + constraints + expected output**. Add planning and verification when task complexity warrants them.

## 4. Choose the right amount of detail

### Small task: one or two sentences

For a simple explanation, rewrite, lookup, or isolated change, state the result and any important constraint. Do not add a project plan, role paragraph, long checklist, or elaborate XML structure unless it helps.

Example:

`Explain what a Java interface is using a small practical example. Keep it beginner-friendly and compare it briefly with an abstract class.`

### Medium task: a compact brief

For a feature, bug investigation, or structured piece of writing, add context, boundaries, and what done means.

### Large or high-impact task: explore, plan, then act

For multi-file features, architecture changes, migrations, complex debugging, or risky work:

1. Ask Claude to inspect the current state and relevant context.
2. Ask it to summarize its understanding and propose an approach.
3. Define which decisions need your approval before implementation.
4. After approval, let it implement in coherent steps.
5. Require a relevant verification pass and an honest report of anything not verified.

Use Plan mode where it is available and useful. A small typo fix generally does not need a planning phase.

## 5. Context: include what changes the answer

Useful context can include:

- The product, project, user, or audience.
- The current behavior and the desired behavior.
- What has already been tried and what failed.
- Relevant technology, versions, architecture, or constraints.
- A reference implementation or example of the desired style.
- Why a constraint exists, when that reason affects decisions.

Do not repeat large files when Claude Code can read them. Point it to the project or relevant area and ask it to inspect the actual source. In Claude chat, attach or paste material it cannot access itself.

### Separate facts from assumptions

If an important fact is unknown, do not silently invent it. Use one of these approaches:

- Ask one focused question if the answer changes the solution materially.
- Use a clearly marked placeholder, such as `[target platform]`, if the user can fill it in.
- State a low-risk assumption and ask Claude to validate it before acting.

## 6. Give a clear task boundary

Good scope prevents collateral changes. Examples:

- `Change only the checkout flow; do not redesign the rest of the site.`
- `Keep the existing public API backward compatible.`
- `Use the libraries already in the repository; do not add a dependency unless necessary.`
- `Do not change database schema or production configuration.`

Avoid impossible constraints that conflict with the goal. If a constraint makes the task infeasible, ask Claude to explain the trade-off rather than silently bypassing it.

## 7. Ask for tools by capability, not by guessed implementation

Claude Code can often infer which built-in tools to use. Prefer:

`Inspect the relevant implementation, search for existing usage, and check Git history if it helps explain the behavior.`

over a rigid list of guessed commands and file paths.

Give tool-specific guidance when it provides knowledge Claude would not otherwise have:

- Explain a proprietary CLI and tell Claude to inspect its `--help` output before using it.
- Document an MCP server's purpose and the operations it exposes.
- Identify the source of truth, environment, or read/write restrictions.
- Tell Claude which logs, test runner, simulator, browser, or external system can verify the result.

Do not claim a connector, MCP server, browser, database, or permission exists unless it is available in the session.

## 8. The Claude Code workflow that produces reliable results

The official Claude Code mental model is an iterative loop: **gather context → take action → verify → repeat**. A prompt should encourage the relevant parts of this loop.

### A. Codebase Q&A before editing

For an unfamiliar repository, begin with questions:

- `Explain the high-level architecture and trace how a request reaches the database. Cite the files you inspected.`
- `Find where this component is instantiated and show the main call paths.`
- `Look through Git history and explain why this function's API evolved this way.`
- `Summarize my commits from this week, separating completed work from merged work.`

This lets you learn what Claude can discover independently before delegating bigger changes.

### B. Feature implementation

A well-shaped feature request should tell Claude:

- The user problem and desired behavior.
- The important acceptance criteria.
- Existing patterns and compatibility requirements to preserve.
- Whether it should plan and ask for approval before broad changes.
- Which tests or manual checks should demonstrate completion.

Do not prescribe every file in advance unless you already know the architecture and those file boundaries matter.

### C. Debugging

Ask for a root-cause investigation, not just a cosmetic patch:

- Reproduce or inspect the failure when practical.
- Trace the failing path and inspect the relevant state, logs, and recent changes.
- Distinguish confirmed causes from hypotheses.
- Make the smallest robust fix.
- Add or update a regression test where appropriate.
- Run the relevant tests and report remaining uncertainty.

### D. Refactoring

State what behavior must remain unchanged, what design problem is being addressed, and what evidence proves the refactor is safe. Ask Claude to inspect the existing patterns and dependencies before changing the structure.

### E. UI and visual work

Describe the user journey, target screens, responsive behavior, design references, and non-negotiable constraints. Give Claude a way to inspect the rendered output (for example, a configured browser or simulator) and iterate against the result. A successful build alone does not prove a UI looks right.

### F. Review

Ask for findings first, ordered by severity, with file/line references and evidence. Tell Claude to distinguish confirmed bugs from suggestions. Avoid asking it to rewrite code while it is performing a review unless you explicitly want a review-and-fix workflow.

## 9. Verification is part of the task

A prompt that says only “implement X” leaves the finish line unclear. Add a verification instruction appropriate to the domain.

| Task | Useful verification |
| --- | --- |
| Code change | Relevant unit/integration tests, type checking, lint, build, and diff review. |
| Bug fix | Reproduce the original failure, then run a regression test. |
| UI work | Run the app, inspect the real screen at relevant sizes, and iterate. |
| Research | Check primary sources, publication dates, and competing evidence; cite claims. |
| Data analysis | Validate inputs, units, missing values, calculations, and totals. |
| Writing | Check audience, tone, factual accuracy, length, and requested format. |
| Operational change | Confirm environment and impact; require explicit approval for consequential actions. |

Be specific about which checks are mandatory and which are optional. Ask Claude to report checks it could not run. Never ask it to claim success merely because it made a change.

## 10. Use examples when consistency matters

Examples are useful when the output must follow a precise tone, schema, format, or pattern. Use a small number of relevant, varied examples. Label examples clearly so Claude can distinguish instructions from sample content.

For a format-sensitive task, provide:

- One representative example of a good result.
- An edge case if the format has tricky cases.
- A short explanation of what matters about the example.

Do not add examples just to make a prompt look sophisticated.

## 11. Structure complex prompts clearly

For prompts containing instructions, context, data, and examples, headings or XML-style tags can reduce ambiguity:

```xml
<goal>Implement a password-reset flow.</goal>
<context>
The application uses ASP.NET Core and the existing email service.
</context>
<constraints>
Preserve the current login API. Do not log reset tokens.
</constraints>
<acceptance_criteria>
- A user can request a reset.
- The token expires after the configured validity period.
- A token cannot be used twice.
- Automated tests cover valid, expired, and reused tokens.
</acceptance_criteria>
<deliverable>
Summarize files changed, tests run, and any remaining risks.
</deliverable>
```

XML tags are optional organization, not a magic model feature. Use plain headings for simpler tasks. Keep data inside clearly marked boundaries so instructions are not confused with quoted or untrusted input.

## 12. Put reusable context in the right place

Do not paste the same project instructions into every prompt. Choose the storage mechanism based on who needs the information and when it should load.

| Mechanism | Best for | Rule of thumb |
| --- | --- | --- |
| `CLAUDE.md` | Short, stable project instructions and conventions. | Keep it concise; include build/test commands, architecture notes, and important constraints. |
| Nested `CLAUDE.md` | Instructions relevant only to a subdirectory. | Put local conventions near the code they govern. |
| Skills (`.claude/skills/.../SKILL.md`) | Reusable, on-demand workflows. | Use a skill for a procedure you repeat, not a dump of permanent facts. |
| User-level settings / memory | Personal preferences across projects. | Keep personal preferences out of shared project policy. |
| MCP | Connections to external services and data. | Document purpose, available operations, and trust boundaries. |
| Hooks | Deterministic actions around tool events. | Use hooks for enforceable automation, not as a substitute for a prompt. |
| Permissions | What Claude may do without asking. | Configure explicit allow/ask/deny rules; do not try to solve permissions with wording alone. |

A root `CLAUDE.md` is loaded into each session, so excessive content consumes context. Put only broadly useful, stable instructions there. Skills can keep longer procedures out of context until invoked.

## 13. Safety and human control

Prompt wording is not a substitute for permission controls. Keep consequential actions bounded:

- Do not expose secrets, API keys, passwords, or private credentials in prompts or committed instruction files.
- Do not ask Claude to bypass permissions or disable safeguards just to avoid approval prompts.
- Require explicit confirmation before deleting important data, changing production systems, sending external communications, spending money, force-pushing, or performing similarly consequential actions unless the user has already clearly authorized that exact action.
- Prefer read-only inspection before write operations where practical.
- State the target environment (local, test, staging, production).
- Ask for a summary of external side effects before approving them.

## 14. GitHub agent safety and human review

When an AI agent works with GitHub, separate repository work from account administration. Use the following policy in Claude Code and in Claude chat when GitHub tools or connectors are available:

1. **Open a PR only; never merge.** The agent may create a branch, commit authorized changes, and open or update a pull request. It must stop there. It must not merge, enable auto-merge, approve its own work, or bypass reviews.
2. **Inspect Files changed before merging.** The human repository owner reviews the complete diff in GitHub's **Files changed** tab before merging.
3. **Review sensitive folders carefully.** Pay special attention to `.github/`, `scripts/`, and `.claude/skills/`, because they can change CI/CD behavior, automation, permissions, installers, and agent instructions.
4. **Keep administration human-controlled.** Never give an agent repository ruleset, branch-protection, repository-settings, Actions-settings, secrets, collaborator-management, visibility, deploy-key, or webhook administration access. The agent must not change these settings.
5. **Limit data access to the requested repository.** Do not inspect the user's GitHub profile, email, private or unrelated repositories, organization membership, notifications, collaborator lists, or unrelated issues/PRs unless the user explicitly requests it and it is necessary.
6. **Protect credentials.** Never ask the user to paste tokens or passwords into chat, prompts, issues, or files. Never print or commit credentials discovered in an environment.
7. **Use least privilege.** Prefer read-only, repository-scoped access. Grant write access only for a specifically authorized task and only to the target repository. Tool availability is not blanket permission.

**Important limitation:** Prompt instructions do not technically sandbox an agent. If a GitHub token, app, connector, or session has permission to read personal data or administer settings, instructions alone cannot revoke that permission. Enforce boundaries with GitHub-side permissions, repository-scoped credentials, and human-owned settings. If a task needs broader access, stop and ask the owner to perform or explicitly authorize that step.

## 15. General prompts beyond software development

The same principles apply outside coding.

### Research

Define the question, date range, geography, source quality, depth, and output format. Ask for citations and publication dates where recency matters. Tell Claude to distinguish verified facts, estimates, and interpretations.

### Writing

Specify audience, purpose, tone, length, key facts, and what must not be changed. Supply a sample if a particular voice or format matters.

### Planning

Specify the goal, deadline, available resources, constraints, dependencies, and what a useful plan should contain. Ask for trade-offs where multiple approaches are realistic.

### Data analysis

Provide the dataset or access path, define columns and units, state the decision the analysis should support, and specify how calculations should be validated. Do not let the prompt imply that correlation proves causation.

## 16. A final quality checklist

Before sending a complex prompt, check:

- [ ] Is the intended outcome explicit?
- [ ] Is the important context present or accessible?
- [ ] Are facts separated from assumptions?
- [ ] Are scope and constraints realistic?
- [ ] Does Claude know whether to answer, investigate, plan, or implement?
- [ ] Is approval required for any broad or consequential action?
- [ ] Is the deliverable format clear?
- [ ] Is there a meaningful way to verify success?
- [ ] Is the prompt no longer than the task requires?

## 17. Sources

- Anthropic, [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- Claude Code, [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- Claude Code, [Skills](https://code.claude.com/docs/en/skills)
- Claude Code, [Best practices](https://code.claude.com/docs/en/best-practices)
- Claude Help Center, [Claude Code power user tips](https://support.claude.com/en/articles/14554000-claude-code-power-user-tips)
- The source talk, [YouTube video](https://www.youtube.com/watch?v=XFYUKBPfUMw)


## 18. Specialized prompt patterns

The core framework has several patterns worth separating into reusable examples:

- **Long-running agent work:** define milestones, per-stage done criteria, checkpoints, dependencies, and an end state. Ask for progress updates when a milestone completes or a blocker appears—not after an arbitrary number of tool calls.
- **Attached files:** identify the files actually supplied, inspect their content, cite page or section locations where possible, and report unreadable or missing data rather than guessing.
- **API system prompts:** distinguish stable system instructions from runtime user messages and retrieved context. Include rules for uncertainty, untrusted input, output schema, and evaluation cases.

See [long-running agent example](../examples/09-long-running-agent-task.md), [attached files example](../examples/10-attached-files.md), and [Claude API system prompt example](../examples/11-api-system-prompt.md).

## 19. Model-specific guidance and over-refinement

Prompt behavior changes between model versions. Read [Model-Specific Prompting](MODEL_SPECIFIC_GUIDANCE.md) before copying older prompt recipes into a newer model. Test against the exact model and environment you intend to use.

Refinement can make a prompt worse by adding unnecessary steps, guessing architecture, removing constraints, or turning a read-only question into implementation. See [Failure Cases](FAILURE_CASES.md) for examples and guardrails.
