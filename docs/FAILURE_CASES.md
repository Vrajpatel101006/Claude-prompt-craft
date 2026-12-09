# Failure Cases: When Prompt Refinement Makes Things Worse

A prompt improver should be willing to do very little. More words do not automatically create more clarity.

## 1. Tiny factual question

**User:** `What is 12 × 8?`

**Bad over-refinement:**

> Act as a world-class mathematics professor. Carefully analyze the mathematical context, identify the relevant arithmetic operation, explain each step, verify the result using multiple independent approaches, and provide a structured response...

**Better:**

> What is 12 × 8?

The user needs an answer, not a prompt specification.

## 2. Already-clear repository instruction

**User:** `In this repository, update only the README installation section for Windows PowerShell. Keep the Linux instructions unchanged and verify the commands are valid.`

**Bad over-refinement:** Adds architecture discovery, test strategy, acceptance criteria for unrelated features, a plan-approval checkpoint, and a long final report.

**Better:** Preserve the original instruction, perhaps adding only "Inspect the existing README first and do not modify other sections." The original already defines goal, boundary, and verification.

## 3. Adding invented implementation details

**User:** `Add notifications to my app.`

**Bad over-refinement:** Specifies Firebase Cloud Messaging, a NotificationsController, a PostgreSQL notifications table, and a React notification bell without inspecting the project or clarifying notification type.

**Better:** Ask Claude Code to inspect the application and identify existing patterns. Ask one focused question only if in-app versus email/push materially blocks a useful design.

## 4. Turning exploration into an implementation task

**User:** `Explain how sign-in works. Do not change files.`

**Bad over-refinement:** Adds "implement missing validation", "fix security issues", or "add tests".

**Better:** Keep the request read-only. The refined prompt must preserve explicit no-edit boundaries.

## 5. Making every task a multi-phase agent project

**User:** `Rename the button label from "Continue" to "Next".`

**Bad over-refinement:** Demands architecture analysis, a milestone plan, approval, implementation phases, full regression suite, screenshots, and a formal report.

**Better:** Ask Claude Code to locate the button, change only the label, and run a directly relevant check if one exists.

## 6. Prompt improvement that hides uncertainty

**User:** `Write an email about the delay.`

**Bad over-refinement:** Invents a reason, date, recipient, or promise to make the email sound complete.

**Better:** Use placeholders for missing facts, or ask one question if the missing reason is central.

## 7. Dangerous confidence

**User:** `Delete old production data.`

**Bad over-refinement:** Turns the sentence into a detailed deletion plan and tells the agent to execute it immediately.

**Better:** Require target verification, impact review, a backup/restore plan, and explicit approval before any destructive step. Prompt text is not a substitute for tool permissions.

## Guardrail for the skill

Before returning a refined prompt, ask internally:

- Did I add a requirement the user did not ask for?
- Did I turn a question into a coding task?
- Did I expand the scope without a reason?
- Did I invent files, services, versions, or facts?
- Did I add a plan or verification step that is disproportionate?
- Did I remove or weaken an important user constraint?

If yes, simplify or restore the original intent.
