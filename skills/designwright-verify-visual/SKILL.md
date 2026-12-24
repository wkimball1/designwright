---
name: designwright-verify-visual
description: Verify a built UI with real browser screenshots. Capture required states at the viewport matrix, inspect the evidence, fix defects, and re-shoot until clean. Selects the client's Playwright MCP — no renderer or MCP server is bundled. Use after any UI implementation, before calling it done.
license: MIT
---

# Designwright Verify Visual

Gives the agent eyes. A UI is not done when the code is written; it is done
when captured evidence shows it renders correctly. This skill selects the
client's browser automation (Playwright MCP or equivalent) — it bundles no
renderer, MCP server, credential, or remote service.

## When to use

Use it after any UI implementation or material UI change, before reporting
completion. Use it again after any fix that touches layout, styling, or
responsive behavior. Do not use it for video rendering.

## Prerequisites

For web surfaces, the client must expose browser automation (Playwright
MCP or equivalent). For a non-browser surface (desktop utility or native
desktop, per the project's `STACK.md`), it must expose desktop capture or
automation and follow the non-browser profile below. If neither is
available, stop and report that visual verification is blocked — do not
claim the UI is verified. When screenshot or network access is blocked,
use the offline recipes in `recipes/` as the implementation reference and
still report visual verification as blocked.

## Procedure

1. **Serve the real surface.** Screenshot the actual built page or app, not a
   mock or a cropped fragment. If the UI needs state (signed in, data
   loaded, error condition), establish that state first.
2. **Capture the required states.** At minimum: default view, primary
   interaction completed (e.g., row sorted, filter applied, dialog open),
   and the empty state. Include the error state where one exists.
3. **Capture the viewport matrix.** 390px (mobile), 768px (tablet), 1440px
   (desktop), and 2560px (wide desktop viewport) — each in light and dark mode
   where the product supports themes. On 2560px, forms, prose, and dashboards
   stay within the profile's content max-width; operational workbenches may
   use a full-width side-by-side evidence layout with capped text columns.
4. **Run default script checks.** Load
   [`scripts/page-checks.js`](scripts/page-checks.js) and follow
   [`references/optional-tests.md`](references/optional-tests.md). Script
   checks are the default measurement pass for a UI change. They run in the
   agent's own browser, not as a GitHub Action.
5. **Inspect the evidence.** Read every screenshot and hunt these defect
   classes: overflow and clipped text, misaligned baselines, inconsistent
   spacing rhythm, low-contrast text, broken dark-mode surfaces, charts that
   render flat or fail to repaint on theme toggle, dead or misaligned
   controls, text-button theme toggles, and mobile layouts that squeeze
   instead of re-patterning. Check every invariant in `rules/invariants.md`.
   Before opening a PR or marking UI work ready, complete this visual-craft
   self-review on the rendered desktop and mobile screenshots:
   - No border clutter or box-in-a-box chrome. Structural dividers use
     `--line-subtle` or tonal layering, not heavy `--line` boxes around nav
     or table chrome. Never put a box border on a bare global `button`
     selector; action buttons use `.btn`, `.btn-primary`, and
     `.btn-secondary`.
   - Realistic sample data: multi-hunk diffs, realistic rows and records,
     never 3-line stubs that only pass DOM checks.
   - Native-feeling mobile touch ergonomics at 390px: full-width touch rows
     in sheets, no cramped side-by-side bordered buttons.
   - Purposeful accent restraint, including Signal Workbench orange only
     where a person must judge, and an icon or settings-only theme toggle.
6. **Score the UX rubric.** After invariants pass, score
   `rubrics/ux-rubric.md`. A rubric score never offsets an invariant fail.
7. **Fix and re-shoot.** Batch all findings into one fix pass, then
   re-capture the affected states and viewports. Repeat until a full matrix
   capture is clean. Cap at three cycles; if defects persist, escalate to
   the user with the evidence attached.
8. **Offer the optional tests when they fit.** For a dense work tool, or two
   versions that are close, offer the hands-on test or side by side from
   [`references/optional-tests.md`](references/optional-tests.md) in one
   question with its cost and gain. Never run those two unasked, and do not
   raise them for a small change.
9. **Hand off the evidence.** Keep the final clean captures with the
   deliverable. Note anything that could not be captured and why.

## Non-browser / desktop profile

Keep the Playwright viewport matrix for web apps. For desktop and other
non-browser surfaces, replace step 3 with this profile and run the rest of
the procedure unchanged:

- **Window resize:** minimum supported, default, and maximized window sizes.
- **DPI scaling:** 100%, 150%, and 200% display scaling.
- **Keyboard and focus:** capture focus-visible state along the full keyboard
  path of the critical flow, including shortcuts.
- **Offline and error states:** network loss, intranet or service
  unavailable, and auth or policy block, each with an actionable message.
- **Real-fixture run:** execute the critical path end to end once against a
  real (non-mock) fixture, not only synthetic data.

## Acceptance contract

A UI passes when: every required state is captured at every matrix viewport
or non-browser profile check, default script checks have been run or
explicitly blocked, no defect from the hunt list is visible, every
invariant in `rules/invariants.md` passes, interactions photographed
actually work (the screenshot proves the state, the control proves the
behavior), and the verifier role is separate from the implementer role.
