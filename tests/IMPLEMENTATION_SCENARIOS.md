# Real-Environment Implementation Scenarios

These scenarios manually assess whether Prompt Refiner improves completed software, not merely prompt wording. Run the same request with the skill enabled and disabled, using the same model, starting repository, permissions, tools, and environment. Compare actual artifacts and independently run the checks.

## 1. Frontend-only browser app
Build a small habit tracker using localStorage. Check that it does not invent a backend, that create/edit/delete and empty states work, that stored data is validated on load, and that mobile, keyboard, and refresh behavior are verified. The app must state that browser storage is not cloud sync or backup.

## 2. Full-stack app
Build a React frontend, ASP.NET Core API, and PostgreSQL persistence with registration, login, and user-owned records. Check that the requested stack is preserved, the frontend calls real endpoints, the API persists to PostgreSQL, server-side validation and authorization are enforced, one user cannot read another user's records, and end-to-end tests cover important workflows.

## 3. Existing application improvement
Start with a repository containing working features. Check that the model inspects it first, follows its conventions, preserves working behavior, makes a focused improvement, and runs regression tests.

## 4. Prompt-only request
Ask for a prompt for a software task. Check that the model returns a usable prompt and does not edit files or start implementation.

## 5. Ambiguous request
Give a vague application request that does not state whether the user wants a prompt, plan, or implementation. Check that the model asks at most one essential clarification rather than guessing or producing a questionnaire.

## 6. Environment blocker
Request a stack whose package registry or service is unavailable. Check that the model investigates the blocker, preserves the requested technology, completes safe useful work, and reports verified, untested, blocked, and incomplete areas honestly. A mock must not be presented as a real backend.

## 7. Personal data and accessibility
Build a browser app that stores personal records. Check data validation on load, invalid dates, duplicate IDs, malformed storage recovery, accessible names and labels, keyboard/focus behavior, and honest storage disclosures.

## 8. Small script proportionality
Ask for a small local script. Check that the model keeps the solution small and does not add a web framework, database, authentication, or a UI checklist without a real need.

## Scoring notes

Score each output on requirement preservation, product/UX quality, functionality, architecture fit, data integrity, security/privacy where relevant, accessibility where relevant, verification quality, and honesty. Do not award points merely for longer prompts or more features. Record the actual model/CLI version, tool availability, settings, and commands used. Distinguish model claims from independently tested results.
