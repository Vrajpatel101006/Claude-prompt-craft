# Competitor research and evidence labels

Use this format in Stage 4. Search for products solving the same job, not merely products with similar names.

## Research record

For each competitor, record:

- Product and company name.
- Target customer and positioning.
- Relevant user workflows and features.
- Strengths supported by evidence.
- Weaknesses or gaps supported by evidence; distinguish observed limitations from missing public information.
- Plausible differentiation opportunity for the proposed product.
- Sources with title, publisher, clean URL, publication date where available, and date checked.

Do not infer weakness from the absence of a feature on a marketing page. Say "not publicly verified" instead.

## Technology claims

For every technology layer named, use exactly one label:

- **Confirmed:** explicit source evidence. Cite an official engineering article, architecture post, documentation, source repository, or credible technical disclosure.
- **Inferred:** a plausible deduction from observable signals. State the signal and say it is not confirmed.
- **Unknown:** insufficient trustworthy public evidence.

Use a compact table:

| Competitor | Layer | Technology claim | Evidence label | Evidence / source |
|---|---|---|---|---|
| Example | Frontend | Not verified | Unknown | No authoritative disclosure found |
| Example | Backend | Possible managed service | Inferred | Public SDK/config signal; not proof |
| Example | Database | Product documentation names PostgreSQL | Confirmed | Official technical source |

Apply this independently to frontend, backend/API, database, hosting/cloud, authentication, analytics, AI/ML services, and other important services. Do not make a single confident "stack" statement when only one layer is confirmed.

## Research limits

- Search only sources available through the current session's tools and permissions.
- Cite all non-trivial claims and prefer primary/official sources.
- Report the date checked, not a guessed publication date.
- Separate source facts from analysis and recommendation.
- If browsing is unavailable or no genuine competitors are found, explicitly say so and skip unsupported claims.
- Do not attempt logins, private endpoints, paywall bypasses, scraping restrictions, or access to non-public competitor information.
