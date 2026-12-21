# Backend decision reference

Read only when a backend is needed. First decide from the requirements: shared multi-device data, accounts, collaboration, protected secrets, server-side integrations, scheduled jobs, or centralized administration may require one. A personal/offline/local-first tool may not.

If no backend is needed, say so and describe local persistence honestly: browser/device-local storage is not cloud backup, shared account data, or secure authorization. Do not add a backend for "future-proofing."

If one is needed, recommend one suitable option and one alternative. For each, use two concise lines to identify frontend, backend/API, database/storage, hosting, auth when relevant, data flow, scaling, cost drivers, and maintenance. Distinguish server-side backend code from a database, browser storage, and demo/mock behavior. Never fake a required service with hardcoded data, localStorage, or mock APIs. Base the recommendation on confirmed goals, skill level, and budget; state uncertainty and the strongest reason it may be wrong.
