# Prompt Refiner Framework

Use this reference when the task needs more than a one-line rewrite.

## Prompt building blocks

1. **Goal:** a concrete outcome, not a vague activity.
2. **Context:** product, user, audience, current state, why it matters.
3. **Inputs:** files, folders, links, sample data, authoritative sources.
4. **Scope:** what is included and excluded; what must remain unchanged.
5. **Constraints:** technology, compatibility, design, budget, time, policy, tone.
6. **Mode:** answer / explain / investigate / plan / implement / review / refine-and-run.
7. **Success criteria:** observable conditions, not subjective promises.
8. **Deliverable:** format, depth, structure, and final summary.
9. **Verification:** tests, builds, source citations, visual check, calculation validation, or review.

Not all blocks are mandatory. Prefer the shortest prompt that fully communicates the job.

## Task-specific patterns

### Codebase Q&A

Ask Claude Code to inspect relevant implementation and trace actual usage. Request file references and distinguish observed facts from inference. Do not tell it to edit unless asked.

### Feature implementation

Include user problem, behavior, acceptance criteria, scope, compatibility constraints, and verification. For large or architectural work, ask it to investigate and present a plan before editing.

### Debugging

Request reproduction where practical, evidence gathering, root-cause identification, a minimal robust fix, regression coverage, and post-fix verification. Distinguish hypotheses from confirmed findings.

### Refactoring

State the design goal and invariant behavior. Ask it to map dependencies and tests before restructuring. Require evidence that behavior was preserved.

### Code review

Request findings ordered by severity with exact locations and reasoning. Separate definite defects from optional improvements. Do not make edits during a review unless asked.

### UI implementation

Describe user flow, target screens, content, responsive constraints, accessibility expectations, and visual references. Provide a way to run and inspect the rendered result. A successful compile is not a visual QA pass.

### Research

Define question, scope, geography, time range, and depth. Require reliable sources, dates, citations, and separation of facts from interpretation. Use primary sources for key claims where possible.

### Writing

Define audience, purpose, tone, length, required facts, exclusions, and output format. Include a style sample only when it helps.

### Planning

Define objective, time horizon, resources, constraints, dependencies, and how trade-offs should be presented.

### Data analysis

Specify data inputs, definitions, units, missing-value handling, calculations, intended decision, and validation. Avoid implying causality from correlation.

## Complexity levels

- **Low:** direct answer or isolated transformation. One short instruction is usually enough.
- **Medium:** one deliverable with multiple requirements. Add context, scope, and acceptance criteria.
- **High:** multiple phases, broad changes, uncertain architecture, external side effects, or high impact. Add discovery, plan, approval boundaries, validation, and a report.

## Do not do these things

- Add a generic “act as an expert” role when it changes nothing.
- Turn every request into a 10-section specification.
- Force step-by-step reasoning disclosure; request concise conclusions and validation instead.
- Invent filenames, technology choices, metrics, sources, or test commands.
- Tell Claude Code to use tools that may not be configured.
- Add “be creative” or “do your best” instead of defining success.
- Require a plan and approval for a tiny, clearly specified change.
- Remove useful constraints just to make a prompt shorter.

## GitHub agent safety and review

For GitHub tasks, include these constraints when applicable:

- Open a pull request only; never merge it, enable auto-merge, approve it, or bypass review.
- Stop after opening/updating the PR and report its URL.
- The human owner must inspect the full **Files changed** diff before merging.
- Review `.github/`, `scripts/`, and `.claude/skills/` with extra care.
- Do not access unrelated personal GitHub data or repositories. Stay within the repository and resources the user identified.
- Do not request or expose tokens, passwords, or other credentials.
- Do not access or modify rulesets, branch protection, repository settings, Actions settings, secrets, collaborators, visibility, deploy keys, or webhooks. Keep these under human owner control.
- Prefer read-only, repository-scoped access; use write access only when explicitly authorized for the target repository.

These are prompt-level instructions, not a security boundary. GitHub permissions and token scopes must enforce actual access limits.

## Suggested output

For most tasks, output one ready-to-copy prompt. Include a short improvement note only when helpful. Ask one question only if an unknown blocks a useful result; otherwise mark a placeholder or assumption clearly.
