# Universal UX & UI invariants

Ten pass/fail outcomes. A surface that fails any invariant is not done. Project memory may tighten these; it may not waive them without a recorded owner decision.

1. **Overlay dismissal.** A modal, drawer, or sheet closes on Escape, on backdrop click, and on a navigation click that leaves the overlay. Pass only if all three work.
2. **Focus return.** Closing an overlay returns keyboard focus to the control that opened it. Pass only if the opener is focused and visible.
3. **Theme toggle.** Light/dark switching is a small sun/moon icon button, or a control inside settings. A text button labeled "Dark mode" or "Toggle theme" fails.
4. **Action feedback.** Every user action that waits, finds nothing, fails, or succeeds shows an explicit loading, empty, error, or success state. A silent no-op fails.
5. **WCAG AA contrast.** Body text is at least 4.5:1 against its background; large text and UI chrome are at least 3:1. Both light and dark themes are checked.
6. **Keyboard navigation.** Every interactive control is reachable and operable from the keyboard, with a visible focus ring. A pointer-only control fails.
7. **No horizontal overflow.** At 390px and 1440px the page does not scroll sideways. Clipped or overlapping text at those widths fails.
8. **Visual hierarchy.** One primary action, one display heading, and a readable scan order. Competing headlines or equal-weight actions fail.
9. **Anti-AI-slop.** No unprompted cream or beige paper background with a serif headline, and no generic purple-gradient SaaS blobs. A brief that demands either look must say so in the project record.
10. **Named controls.** Every control has an accessible name. Icon-only buttons use `aria-label`. An unnamed icon fails.

These invariants are the acceptance authority for `designwright-verify-visual` and `designwright-independent-critique`. The UX rubric scores quality after the invariants pass; it never offsets a fail.
