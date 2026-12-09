# Example 4 — Review code without silently rewriting it

## Rough request

`Check if my code is good.`

## Refined prompt

~~~text
Review the current changes for correctness, security, reliability, performance, and maintainability.

Inspect the diff and the surrounding code needed to understand behavior. Prioritize actionable defects over style preferences. For each finding, include severity, the exact file and line (when available), the scenario that causes the problem, and why it matters.

Separate confirmed issues from suggestions or questions. If you find no significant issues, say so and mention what you reviewed. Do not edit files or create a commit; this is a review only.
~~~

## Why it is better

It defines review dimensions, requests evidence and severity, and separates review from implementation.
