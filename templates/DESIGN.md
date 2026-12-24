# DESIGN.md — Direction & Anti-Default Contract

Profile: `<marketing-site | internal-b2b-tool | consumer-mobile-app | operational-workbench>`
Theme Mode & Kit/Custom Name: `<Base Kit | Kit Remix | Creative Theme> / <kit-id or custom name>`
Core Tokens: `<surface, ink, accent, type roles, density>`
Active Patterns: `<pattern ids from patterns/patterns.json>`
Invariants Status: `<pass | fail + failing invariant ids>`

Copy this template into a project as a proposed `DESIGN.md` only after the theme mode is chosen. Fill it from project evidence; nothing here is a default identity.

## 1. Point of View (Pick One)
- Archetype: `<e.g., Technical Instrument | Editorial Broadsheet | Tactile Studio | High-Density Ops>`
- Primary Job Tone: `<calm, fast, auditable, expressive>`

## 2. Explicit Anti-Cliché Bans (Unless Brief Demands Otherwise)
- No unprompted warm-cream / parchment AI surfaces.
- No default purple-to-blue gradients or uniform rounded-card bento grids.
- No decorative SaaS marketing headers on utilities or record-conversion tools.
- No raw shadows without elevation rules or uncalibrated contrast.
- No text-button theme toggle; use a sun/moon icon or a settings control.

## 3. Token Roles (Owning Layer: CSS / Theme)
Role names match `templates/design-tokens.template.json`. Values come from the project, never from this template.
- Surfaces: `surface`, `surface-raised`, `surface-sunken`, `line`, `line-subtle`
- Chrome: never put a box border on a bare global `button` selector. Action buttons use `.btn`, `.btn-primary`, and `.btn-secondary`. Sidebar links, sortable table headers, clickable cell IDs, and mobile sheet rows stay borderless. Structural dividers use `line-subtle`; interactive control outlines use `line`.
- Ink: `ink`, `ink-secondary`, `ink-tertiary`
- Accent & Semantic: `accent`, `accent-ink`, `success`, `warning`, `danger`, `info` (status is dot + text, never color alone)
- Type: exactly three roles, `display`, `body`, and `data` (tabular numerals)
- Motion: duration scale, easing, `prefers-reduced-motion` fallback.

## 4. Comparative Reference Gate (If Used)
Reference names, URLs, source pins, and license evidence stay in the project's decision record, never in this file (see `skills/designwright-direction/references/comparative-reference-intake.md`).
- Reference decision record ID: `<ID>`
- Source-influence cap respected (max 1 adopted principle per reference; <= 1/3 of packet weight): `<pass/fail>`
- Blind origin check: `<pass/fail + reviewer>`
