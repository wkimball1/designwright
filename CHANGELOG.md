# Changelog

## Unreleased

- Added a lightweight open-source app reference catalog in `catalog/`: `catalog.json` plus `catalog/README.md`, with 52 apps from the public everything and builder repositories. Each entry records name, category, purpose, resemblance, completeness, license, reusable patterns, and pinned plus current upstream folder links. The catalog does not vendor app source. MIT and Apache-2.0 reuse requires attribution; AGPL-3.0-only apps are inspiration only; third-party assets keep their own licenses. Optional local checkouts use `DESIGNWRIGHT_EVERYTHING_CHECKOUT`, `DESIGNWRIGHT_BUILDER_CHECKOUT`, or untracked `catalog/local-checkouts.json`, and otherwise fall back to the public links. Skills, README, and agent-setup now say when to consult the catalog. Local validation checks the catalog contract.
- Added Claude Code, GitHub Copilot, Codex, and Cursor plugin and marketplace manifests that point at the repository root, plus README and agent-setup install paths for those marketplaces and for `npx skills add wkimball1/designwright`. Root `plugin.json` remains the Agent Plugins 1.0.0 manifest. Local validation now checks that the new manifests parse, match `plugin.json` name and version, and use relative root sources.
- Added 11 offline UX mechanic recipes: bulk-action bar, undo snackbar, command palette, mobile bottom sheet, onboarding checklist, filter-chip recovery, blast-radius destructive confirm, inline edit with auto-save, operational data table, record/file compare, and code diff viewer. `recipes/preview.html` is a self-contained showcase of all 22 recipes with kit switching and an icon theme toggle.
- Polished the showcase and the 11 new recipes so navigation, tables, diffs, sheets, and review surfaces use tonal layers and hairlines instead of boxed wireframe borders.
- Added `line-subtle` to all six kits and `tools/validate_theme.py`. `--line` stays at 3:1 for interactive control outlines; `--line-subtle` is the softer structural hairline. Documented the borderless-chrome versus action-button CSS convention and a mandatory screenshot visual-craft self-review before UI work is marked ready.
- Scrubbed public-repo workplace and owner-handle wording outside the required package identity, and added self-contained labels for every kit, token, recipe, and checklist item.
- Added the `operational-workbench` profile and `signal-workbench` kit: one orange signal color, dark-first tonal layers, human-in-the-loop invariants, and side-by-side evidence layouts.
- Every base kit now has an intentional open-licensed font pairing, a 4-part accent set (`accent_fill`, `accent_text`, `accent_wash`, `on_accent`), and a `carbon_index_tokens` block that can be posted to Carbon Index with no translation. Data-heavy kits use a slashed-zero monospace.
- Profiles and `page-checks.js` now cover the wide 2560px desktop viewport, including a 90ch prose cap.
- Recipes carry Carbon Index metadata (`level`, demo states, `prefers-reduced-motion`, `--ix-*` tokens) and stay offline-ready. Direction may query Carbon Index when `DESIGN_LIBRARY_URL` and `AGENT_API_TOKEN` are set, and otherwise falls back to local kits and recipes.
- Bumped the portable manifest to 0.5.0. Added `rules/invariants.md` (ten pass/fail UX and UI outcomes), three app profiles, five base kits with light and dark tokens, `patterns/patterns.json` with `when_to_use` and `avoid_when`, offline recipes, `rubrics/ux-rubric.md`, and a five-line `DESIGN.md` summary header.
- Theme modes are Base Kit (auto-picked from the app profile), Kit Remix, and Creative Theme. Unbranded new projects no longer stall on a 2-3 direction picker. `tools/validate_theme.py` checks WCAG AA contrast, light/dark surface separation, and anti-slop rules before UI code is written. `tools/save_theme.py` stores a validated custom theme under `kits/`.
- Incorporated draft PR #5's `page-checks.js` as the default UI measurement pass in the agent's own browser. Hands-on and side-by-side tests stay optional. No GitHub Actions workflow is added.
- Added an optional divergent redesign mode to `designwright-direction` (`references/divergent-redesign-mode.md`) for big redesigns: two designers work apart from one brief and one shared fixture set, cross-critique, one revision round, a blind deciding reviewer, pictures before code, one meaning per color, and a kept record. It is offered once when a trigger fits and never started unasked; a no falls back to the normal procedure. It works with a single model and has been tried on one project so far. `designwright-ui-loop` adds a short Optional modes rule for this and any later mode. Still exactly ten skills.
- Added v0.3 contract templates: `templates/STACK.md` (policy-gated `Allowed` / `Conditional` / `Blocked` stack matrix and UI/engine boundary), `templates/DESIGN.md` (anti-cliché bans, token roles, reference ledger), and `templates/UX_SPEC.md` (primary workspace, three-step critical path, required states, ergonomics).
- Added `docs/taste-ledger.md` (append-only miss log) and `docs/maintenance-and-growth-plan.md` (per-project, monthly, and quarterly rhythms plus an intake filter).
- `designwright-direction`: checks `STACK.md` eligibility before locking a direction, rejects unreasoned anti-cliché ban hits, works in skeleton then aesthetic passes, and records why alternatives were rejected.
- `designwright-ui-loop`: adds a UX spec step between direction and component selection, and a runtime parity gate after implementation.
- `designwright-verify-visual`: keeps the Playwright viewport matrix for web and adds a non-browser / desktop profile.
- `designwright-independent-critique`: scores sameness, state clarity, and surface fit 0 to 2 against the project's contracts, and requires diff-backed closure.
- Added `tools/validate_v03_additions.py`: checks the v0.3 templates and docs exist, every `STACK.md` runtime row has a valid status or placeholder, the decision log is present, `DESIGN.md` holds no reference URL, and the UX spec lists its required states.
- The portable validator now also enforces Agent Skills portability rules locally (frontmatter keys, name format, 64/1024 length limits, resolving skill links, no symlinks), so the Hermes doctor is optional.
- Tests cover both validators in `tools/test_validate_portable_plugin.py`. The portable manifest and the exact ten-skill contract are unchanged.
- Templates ship as blanks: `STACK.md` statuses are placeholders, `DESIGN.md` token roles match `templates/design-tokens.template.json` and keep reference sources in the decision record, and UX states are product-neutral.
- The local validator parses skill frontmatter as YAML. An unquoted colon in a description fails validation.

## 0.3.0

- Added `designwright-ui-loop`: the standardized UI build conveyor — surface-mode picker, direction, component selection, craft gate, independent critique, visual verification, and decision log. Your agents' default UI process.
- Added `designwright-verify-visual`: browser-screenshot verification loop at the viewport matrix (390/768/1440, light + dark), selecting the client's Playwright MCP. No renderer or MCP server is bundled.
- Added `designwright-data-density`: production checklist for data-dense screens — tables, loading/empty/error/partial states, scale strategy, annotated charts, keyboard access.
- Added `templates/design-tokens.template.json`: shared cross-project token starting point (color roles, three type roles, spacing rhythm, radii; light + dark).
- Added the `.design/decisions.md` decision-log convention so future sessions read settled UI decisions instead of re-litigating them.
- Preserved the portable plugin boundary: no renderer, MCP server, provider credential, remote service, or publishing runtime is bundled.
- Updated local validation to enforce exactly ten approved Agent Skills and the Designwright 0.3.0 manifest.

## 0.2.0

- Added `designwright-video-direction` for provider-agnostic, evidence-backed video production contracts.
- Added `designwright-video-critique` for independent timestamped audiovisual realism and quality review.
- Added Video Studio product, architecture, free/local-first tool-routing, realism QA, learning-loop, and agent-handoff specifications under `docs/video-studio/`.
- Preserved the portable plugin boundary: no renderer, MCP server, provider credential, remote service, or publishing runtime is bundled.
- Updated local validation to enforce exactly seven approved Agent Skills and the Designwright 0.2.0 manifest.

## 0.1.1

- Added a provenance-verified, principle-only intake protocol for using owner-authorized external design references while producing an original initial project `DESIGN.md`.
- Added source-influence caps, a required project-evidence transformation matrix, and an independent blind-origin review gate.
- Documented immutable, disabled-by-default Hermes installation and read-back verification.

## 0.1.0

- Added the first portable Agent Plugins v1 package for Designwright.
- Added five project-adaptive, evidence-first Agent Skills covering initialization, direction, component intelligence, evidence loops, and independent critique.
- Added local manifest and package-boundary validation.
