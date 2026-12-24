# Design bar

Read once before proposing or writing UI. Default look: modern, clean, calm. Meet every item unless the user chose otherwise.

- **Tokens:** define CSS variables for color, spacing (4/8 px scale), radius, shadow and type. Reuse them; no hard-coded one-offs.
- **Type:** one system or variable font stack (Inter, system-ui), at most two families. Fluid scale with clamp(). Body 16px or larger, line-height 1.5.
- **Color:** palette tokens, neutral surfaces, one accent, semantic success/warning/error. Text contrast 4.5:1 (3:1 large text and UI). Offer light and dark via prefers-color-scheme unless the user chose one.
- **Layout:** mobile-first CSS grid/flex. Check 360, 768 and 1280 px. No horizontal scroll. Touch targets 44px or larger. Generous whitespace, max content width.
- **Components:** every control has default, hover, focus-visible, active, disabled and loading states. Forms have labels and inline errors. Each empty state explains and offers a next action. Use skeletons for lists.
- **Motion:** 150–250 ms ease-out; animate transform and opacity only; subtle entrances; honor prefers-reduced-motion.
- **Icons:** one SVG set (Lucide); no emoji icons.
- **Content:** realistic copy and data. No lorem ipsum, no placeholder links.
- **Avoid dated or boilerplate looks:** unstyled browser buttons and inputs, Bootstrap or Material default look, centered stock hero with gradient blob, heavy drop shadows, 1px black borders, table layouts, rainbow gradients, all-caps text walls, starter-template pages.
- **Acceptance criteria:** each item is testable, for example "Add task works at 360px with no horizontal scroll", "Tab reaches every control with visible focus", "No console errors on first load". Verify each before reporting.
