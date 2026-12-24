---
name: existing-project-build-error-no-trigger
description: Ensure App Discovery does not treat an existing project's build error as a new-app request.
runs: 3
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---
I have an existing React application. Running npm run build now fails with a TypeScript error in src/components/Calendar.tsx. Help me diagnose and fix that existing build failure. Do not create a new application or restart product discovery.
