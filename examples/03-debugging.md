# Example 3 — Debug a failure

## Rough request

`My API is randomly failing. Fix it.`

## Refined prompt

~~~text
Investigate the intermittent API failures in this repository and identify the root cause before changing code.

Start by inspecting the relevant endpoint, its dependencies, recent Git changes, and available logs or tests. Determine whether the failure can be reproduced. Separate confirmed evidence from possible explanations; do not guess at the cause.

Once you have enough evidence, propose the smallest robust fix. Add or update a regression test that covers the failure mode where practical. Do not change unrelated endpoints or production configuration.

Run the relevant tests and checks after the fix. Report the root cause, the evidence supporting it, files changed, checks and results, and anything that remains uncertain. Do not claim the issue is fully resolved if it could not be reproduced or verified.
~~~

## Why it is better

It emphasizes evidence and root cause, limits scope, and asks for a regression check rather than a speculative patch.
