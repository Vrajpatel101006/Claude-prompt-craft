# Backend decision and architecture comparison

Use this reference in Stage 5. Start by asking whether the requirements need a backend. Do not assume a backend is inherently more professional or necessary.

## Decide whether a backend is needed

A server-side backend is commonly needed for shared multi-device data, accounts, roles, collaboration, central business rules, server-side secrets, integrations that must keep credentials private, scheduled jobs, or centralized administration. These requirements still need to be checked in context.

A frontend-only app can be appropriate for a local tool, a personal prototype, offline-first workflow, or user-requested browser persistence. State clearly that browser storage is device/browser-local and is not a cloud backup, shared account database, or secure authorization boundary.

Ask first, in plain language: **Does this app need a backend (accounts, shared data, sync, server-side logic, or protected integrations), or should it work locally without one?** Do not ask this again if the user already clearly answered.

## If a backend is required

Present two or three options suited to the confirmed constraints. Do not mechanically compare technologies unrelated to the app.

For each option cover:

| Layer / factor | What to explain |
|---|---|
| Frontend | Framework and rendering/client shape |
| Backend/API | Runtime, framework, API boundary, business logic |
| Database/storage | Database or storage service, data ownership, migrations |
| Hosting | Where frontend, API, and data run |
| Auth | Authentication and authorization only where needed |
| Data flow | How the client calls the API and how the API accesses data |
| Scaling | The likely next bottleneck and realistic path to grow |
| Cost | Free-tier assumptions, variable pricing risk, and what causes spend |
| Maintenance | Operational complexity, backups, upgrades, and debugging |

Clearly distinguish:

- **Backend:** trusted server-side application code.
- **Database:** durable data storage; it is not a backend by itself.
- **Browser storage:** local persistence for that browser profile; not a remote database or secure account store.
- **Mock:** test/demo behavior only; not a production integration.

Recommend one option using the user's confirmed goals, skills, and budget. State confidence and the strongest reason the choice could be wrong. Ask the user to choose an option or propose another. Do not start implementing until Stage 9 confirmation.

## If no backend is needed

Accept the decision. Describe the chosen local persistence approach and its limitations. Do not silently introduce accounts, cloud sync, external databases, APIs, auth, or a backend "for future-proofing."
