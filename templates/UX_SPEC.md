# UX_SPEC.md — Interaction & State Contract

- **Primary Artifact / Workspace:** `<what the visitor works on; in Operate mode it should own most of the first viewport (about 70%)>`
- **Critical Path (3 steps max):** `<e.g., input -> inspect/transform -> verify/export>`
- **Required States:**
  - Empty / First-run (sample/fixture affordance, zero fluff)
  - Loading / Streaming (progress, cancel, partial output)
  - Warning / Partial result (what changed, what was skipped or dropped, with counts)
  - Error / Auth or Policy block (actionable next step, no stack-dump wall)
  - Undo / Revert (reversible edits & destructive actions)
- **Ergonomics Matrix:**
  - Keyboard/focus order & shortcuts
  - Responsive / window-resize & DPI scaling behavior
