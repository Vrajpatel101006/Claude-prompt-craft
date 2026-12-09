# Example 9 — Long-running, multi-stage agent task

## Rough request

`Modernize this monolith over several days. Work through the modules one by one and keep me informed.`

## Refined prompt

~~~text
Help modernize this application incrementally. Treat this as a multi-stage project, not a single broad rewrite.

Start by exploring the repository and identifying the major modules, dependencies, test coverage, and highest-risk areas. Do not make broad changes during discovery. Propose a staged plan with:
- A clear outcome and completion criteria for each stage.
- Dependencies and risks.
- The smallest useful first milestone.
- Tests or checks that will validate each milestone.
- Decisions that require my approval.

After I approve the plan, work through one milestone at a time. Keep changes reviewable, preserve existing behavior unless a behavior change is explicitly agreed, and maintain a concise progress summary with completed work, current status, blockers, and next steps. Do not send updates after an arbitrary number of tool calls; update me when a milestone completes or a material blocker appears.

Before declaring completion, run the relevant tests, review the diff, and report what was verified and what remains.
~~~

## Why it is better

It defines a durable workflow with milestones and checkpoints without imposing noisy, arbitrary progress updates.
