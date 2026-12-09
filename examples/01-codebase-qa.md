# Example 1 — Understand an unfamiliar codebase

## Rough request

`Explain this project to me.`

## Refined prompt

~~~text
Explore this repository and explain how the application is structured. Start with the entry points, major modules, and the path of a typical user request through the system. Inspect the actual files rather than guessing from folder names.

Keep the explanation beginner-friendly. Include a short architecture overview, the most important files to understand first, and the commands used to run and test the project if they are discoverable. Cite file paths for important claims. Do not modify any files.
~~~

## Why it is better

It defines the scope of the explanation, tells Claude Code to use repository evidence, asks for a useful learning order, and explicitly prevents edits.
