---
name: designwright-ui-loop
description: "Run the standardized UI build loop end to end: pick a surface mode, build through the designwright skills, pass the craft gate, take an independent critique, verify visually, and log decisions. Use for ANY UI task."
license: MIT
---

# Designwright UI Loop

The mandatory conveyor belt for UI work. It sequences the designwright skills
into one bounded loop so agent teams produce consistent, production-ready
interfaces without per-project improvisation.

## When to use

Use it for any UI task: new screens, redesigns, components, polish passes.
Do not use it for video work (see `designwright-video-direction`) or for
non-visual engineering.

## Procedure

1. **Pick the mode from the surface, not the product.** State it in one line.
   - **Operate** (default): dashboards, admin tools, data tables, settings,
     editors. The visitor completes a task — scanability, consistency, and
     native expectations outrank expression.
   - **Persuade**: landing pages, marketing, pricing. The visitor decides.
   - **Read**: docs, changelogs, help. The visitor understands something.
   Then pick the app profile from `profiles/`: `marketing-site`,
   `internal-b2b-tool`, `consumer-mobile-app`, or `operational-workbench`.
2. **Establish the project record.** Run `designwright-init` if the project
   has no `.design/project.json`. For an unbranded new project, do not stall
   on a 2-3 direction picker. Run `designwright-direction` and choose one
   Theme Mode: **Base Kit** (auto-picked from the profile), **Kit Remix**
   (start from a kit, swap palette, type, or density), or **Creative Theme**
   (synthesize an original theme). Validate the theme with
   `python tools/validate_theme.py` before any UI code is written. For
   constrained changes, reuse the approved direction. For a big redesign,
   offer Direction's optional divergent mode (see Optional modes).
3. **Write the UX spec.** After the theme mode is chosen and before component
   selection, record the primary workspace, a critical path of three steps
   or fewer, required states, and the ergonomics matrix in the project's
   UX spec (start from `templates/UX_SPEC.md`). For constrained changes,
   reuse the approved spec. Fill the five-line header in `templates/DESIGN.md`.
4. **Select components in order.** Run `designwright-component-intelligence`.
   `project-local -> approved private -> approved curated external -> new`.
   A later tier never bypasses a qualified earlier tier. Prefer patterns
   from `patterns/patterns.json` whose `when_to_use` matches; skip a pattern
   when `avoid_when` matches. When the brief names a product category such as
   CRM, invoicing, or a help desk, consult `catalog/README.md` and
   `catalog/catalog.json` for comparable implementations and patterns. Check
   license before reuse. When screenshot or network access is blocked,
   implement from the offline recipes in `recipes/`.
5. **Implement the approved slice.** Build only what the direction approves.
   For data-dense screens, apply `designwright-data-density` during the
   build. Use project-owned shared tokens when they exist; otherwise start
   from the chosen kit under `kits/`. Record new tokens in the project
   record (start from `templates/design-tokens.template.json`). Theme
   switching is a sun/moon icon or a settings control, never a text button.
6. **Pass the runtime parity gate.** When the build used mocked auth, data,
   credentials, IPC, or network, re-run the critical path against the real
   production-lane boundaries recorded in the project's `STACK.md`
   (auth, credential handling, IPC, offline or intranet) using
   project-approved non-production access. Never request or store a
   credential; a boundary that cannot be exercised is reported unverified,
   not passed.
7. **Pass the craft gate before calling it done.** No UI edit ships without it:
   - no lorem ipsum — every label, number, and empty state is realistic;
   - type has exactly three roles (display, body, data/mono) with tabular
     numerals on every figure;
   - status is a color language: dot + text badge, never color alone;
   - contrast meets WCAG AA on every text/background pair;
   - dark mode is a designed second theme, not an inversion;
   - mobile is an intentional layout (bottom tab bar or equivalent native
     pattern), not a squeezed desktop;
   - every invariant in `rules/invariants.md` passes;
   - never apply a box border to a bare global `button` selector; action
     buttons use `.btn`, `.btn-primary`, and `.btn-secondary`, while sidebar
     links, sortable table headers, clickable cell IDs, and mobile sheet
     rows stay borderless;
   - structural dividers use `--line-subtle` or tonal layering; interactive
     control outlines use `--line`.
   Fix every gate failure in one batch. One pass, then stop. If the
   `impeccable` skill is installed alongside designwright, its audit
   playbook may be used as the mechanical half of this gate; the checklist
   above remains the acceptance authority.
8. **Take an independent critique.** Run `designwright-independent-critique`
   with a reviewer role separate from the implementer, using
   `rubrics/ux-rubric.md`. Fix only accepted findings. Limit churn:
   critique once, fix once.
9. **Verify visually.** Run `designwright-verify-visual`: capture required
   states at the viewport matrix, run default `page-checks.js` script
   checks, inspect the evidence, fix, re-shoot. A screenshot alone is not
   proof — the verifier role stays separate. Hands-on and side-by-side
   tests stay optional (see Optional modes). Before opening a PR or marking
   UI work ready, complete the visual-craft self-review on rendered desktop
   and mobile screenshots:
   - no border clutter or box-in-a-box chrome; structural dividers use
     `--line-subtle` or tonal layering, not heavy `--line` boxes around nav
     or table chrome;
   - realistic sample data, including multi-hunk diffs and realistic
     rows/records, never 3-line stubs that only pass DOM checks;
   - native-feeling mobile touch ergonomics at 390px, with full-width touch
     rows in sheets and no cramped side-by-side bordered buttons;
   - purposeful accent restraint (Signal Workbench orange only where a
     person must judge) and an icon or settings-only theme toggle.
10. **Log decisions.** Append to the project's `.design/decisions.md`: date,
   decision, rationale, alternatives rejected, approver. Future sessions
   read it instead of re-litigating settled choices.

## Optional modes

Some steps carry an optional mode, such as Direction's divergent redesign
mode or Verify Visual's optional hands-on and side-by-side tests. An
optional mode never starts unasked. When its stated trigger fits, offer it
once per piece of work, in one question with one line on its cost and its
gain. Read `.design/decisions.md` first, and after a no, do not offer it
again unless the owner raises it. On a yes, run it; on a no or no answer,
continue the standard loop and log the answer in `.design/decisions.md`.
Default script checks are not optional. Any optional mode added later
follows the same rule.

## Default quality bar

Unless the project record overrides them, these hold:
- Prefer the kit's open-licensed font pairing with system fallbacks. Self-host
  those fonts when the project's `STACK.md` allows it. Never require a CDN at
  work. Hand-drawn inline SVG. No remote images.
- Every control works: sort, filter, search, toggles. A dead control is
  a defect.
- Copy is domain-native: name real concepts from the project's domain,
  not generic placeholders.
- No cream-paper serif look and no purple-gradient SaaS blobs unless the
  brief demands that look.

Project constraints outrank these defaults. Central guidance supplies
method; the project supplies identity.

## Report contract

Report: the mode, profile, and theme mode; the direction and component
sources used; the UX spec used; what the runtime parity gate, craft gate,
critique, script checks, and visual verification each found and what was
fixed (counts suffice); absolute paths to deliverables;
and anything unverified. Do not ask the user to do the critiquing — the
loop is the review.
