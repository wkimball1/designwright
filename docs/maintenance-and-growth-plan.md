# Maintenance & Growth Plan (Designwright v0.3+)

Treat Designwright as a versioned governance and taste system with three rhythms plus an intake filter. The files under `templates/` are reusable blanks; each project keeps its own filled-in `STACK.md`, `DESIGN.md`, and UX spec.

## 1. Per-Project Loop (Automatic Compounding)
- Log misses in `docs/taste-ledger.md` (in this source repository) before closing a task (AI clichés, awkward flows, auth/credential or runtime blocks).
- Update the project's own `STACK.md` (`Allowed` / `Conditional` / `Blocked` table and UI/engine contract) whenever IT/security constraints change.
- Promote proven UI/UX primitives into project-local or approved private tiers before relying on external references.

## 2. Monthly Maintenance (Taste & Runtime Hygiene)
- Promotion rule (2+ occurrences): scan `docs/taste-ledger.md` and promote repeated failures into `templates/DESIGN.md` bans, `templates/UX_SPEC.md` required states, or `templates/STACK.md` guidance.
- Prune stale bans that no longer match current LLM defaults or over-constrain legitimate brand work.
- Re-verify source pins, licenses, and blind-origin rules for any comparative external references.
- Re-verify `catalog/catalog.json` pins, licenses, completeness notes, and public upstream links. Keep app source out of this repository.

## 3. Quarterly Upgrade (Architecture & Ecosystem)
- Re-evaluate stack eligibility guidance (.NET, Python, UI frameworks, desktop shells) against current credential/security policies and OS/browser support.
- Audit the v0.3 gates in `skills/designwright-direction`, `designwright-ui-loop`, `designwright-verify-visual`, and `designwright-independent-critique` against `templates/` to prevent overlap or contradictions.
- Release on an immutable commit: run `python -m pip install -r tools/requirements.txt`, then `python tools/validate_portable_plugin.py`, `python tools/test_validate_portable_plugin.py`, `python tools/validate_v03_additions.py`, and `python tools/validate_theme.py kits/crisp-utility`, then adopt via pinned ref + disabled read-back. Keep these checks local; do not add a GitHub Actions workflow.

## 4. Intake Filter for New Knowledge & Resources
1. Does it change a decision or catch a real bug? (Skip pure hype.)
2. Where does it live? (`templates/` for contracts, `docs/taste-ledger.md` for evidence, `skills/` for gates, `tools/` for checks, `kits/` for validated themes, `recipes/` for offline coded references, `catalog/` for open-source app references, `rules/` and `rubrics/` for pass/fail outcomes.)
3. Is it runtime-agnostic or policy-gated?
4. Can a validator or critique rubric enforce it?
