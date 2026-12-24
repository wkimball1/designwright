# Universal UX & UI invariants

Ten pass/fail outcomes. A surface that fails any invariant is not done. Project memory may tighten these; it may not waive them without a recorded owner decision.

1. **Overlay dismissal.** A modal, drawer, or sheet closes on Escape, on backdrop click, and on a navigation click that leaves the overlay. Pass only if all three work.
2. **Focus return.** Closing an overlay returns keyboard focus to the control that opened it. Pass only if the opener is focused and visible.
3. **Theme toggle.** Light/dark switching is a small sun/moon icon button, or a control inside settings. A text button labeled "Dark mode" or "Toggle theme" fails.
4. **Action feedback.** Every user action that waits, finds nothing, fails, or succeeds shows an explicit loading, empty, error, or success state. A silent no-op fails.
5. **WCAG AA contrast.** Body text is at least 4.5:1 against its background; large text and UI chrome are at least 3:1. Both light and dark themes are checked. `accent_text` is at least 4.5:1 on page, panel, and raised surfaces; `on_accent` is at least 4.5:1 on `accent_fill`.
6. **Keyboard navigation.** Every interactive control is reachable and operable from the keyboard, with a visible focus ring. A pointer-only control fails.
7. **No horizontal overflow.** At 390px, 1440px, and 2560px the page does not scroll sideways. Clipped or overlapping text at those widths fails. On a 2560px desktop, unrestrained prose wider than 90ch fails unless the surface is an intentional side-by-side evidence layout with capped text columns.
8. **Visual hierarchy.** One primary action, one display heading, and a readable scan order. Competing headlines or equal-weight actions fail. Structural dividers use `--line-subtle` or tonal layering. Interactive control outlines use `--line`. A bare global `button` selector never carries a box border.
9. **Anti-AI-slop.** No unprompted cream or beige paper background with a serif headline, and no generic purple-gradient SaaS blobs. A brief that demands either look must say so in the project record.
10. **Named controls.** Every control has an accessible name. Icon-only buttons use `aria-label`. An unnamed icon fails.

## Operational workbench invariants

These apply when the profile is `operational-workbench` or the kit is `signal-workbench`.

11. **No pre-selected decision.** A question, approval, or choice never opens with an answer already chosen.
12. **Enter does not approve.** Enter cannot approve, send, or accept until a person has made an explicit choice.
13. **Raw evidence stays visible.** A summary never hides the raw source a person must judge.
14. **Key-caps on buttons.** When a shortcut exists, the key-cap sits on the button it presses. There is no separate shortcut bar.
15. **One signal color.** One orange means "a person is needed here." Done is plain words, never green, and status is never a rainbow of pills.

These invariants are the acceptance authority for `designwright-verify-visual` and `designwright-independent-critique`. The UX rubric scores quality after the invariants pass; it never offsets a fail.
