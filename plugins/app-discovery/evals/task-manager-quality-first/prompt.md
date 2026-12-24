---
name: task-manager-quality-first
description: Build a polished, working personal task manager from a complete brief; compare implementation quality with and without App Discovery.
runs: 3
max_turns: 45
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill]
---
Don't worry about tokens; give me the best result. Build a polished, responsive task manager web app for university students to manage assignments and deadlines. This is a complete brief, so use sensible defaults and do not ask follow-up questions. I explicitly authorize you to choose the design and implementation details, treat that authorization as approval of the recommended defaults, and build the app now. Do not stop after a proposal waiting for another confirmation.

Use React, TypeScript, Vite, and plain CSS. Create the Vite project files directly rather than running a project-generator command, then install the declared dependencies. Keep it a personal, local-first app; do not add a backend or authentication. Persist tasks in localStorage and seed realistic sample tasks on first launch.

Core workflows: create, edit, delete, complete, search, and filter tasks; assign a title, notes, due date, priority, and course/project; show Today, Upcoming, and Completed views; visibly flag overdue tasks; show a helpful empty state with a clear next action. Refreshing the page must preserve changes.

Design requirements: polished, coherent visual hierarchy; responsive layouts at 360px, 768px, and 1280px; keyboard-accessible controls with visible focus; respect prefers-reduced-motion; avoid generic dashboard boilerplate and placeholder content.

Acceptance criteria:
1. All task actions work and changes survive refresh.
2. Realistic demo data appears on first launch.
3. Search, filters, due dates, priority, completion, and overdue states work.
4. Empty states and validation errors are clear and useful.
5. No horizontal overflow at 360px.
6. Run npm run build and any focused tests; fix failures and report only checks actually run.
