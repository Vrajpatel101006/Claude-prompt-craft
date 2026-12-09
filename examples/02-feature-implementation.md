# Example 2 — Implement a feature

## Rough request

`Add dark mode to my app.`

## Refined prompt

~~~text
Implement a dark mode for this application.

First inspect the existing UI structure, styling approach, theme handling, and component conventions. Reuse the current design system rather than introducing a separate styling system or unnecessary dependencies.

Requirements:
- Users can switch between light and dark themes.
- The selected theme is applied consistently across the app.
- Text, controls, borders, and interactive states remain readable.
- The layout and existing behavior must not regress.
- Follow the project's existing persistence approach if one exists; do not add a new storage mechanism without a reason.

If the implementation affects multiple parts of the app or requires an architectural choice, summarize the approach before making broad changes. After implementation, run the relevant checks and inspect the rendered UI if a browser or screenshot workflow is available.

In your final response, summarize the behavior added, important files changed, checks actually run, and any remaining limitations.
~~~

## Why it is better

It leaves design-system discovery to Claude Code but makes behavior, consistency, compatibility, and validation explicit.
