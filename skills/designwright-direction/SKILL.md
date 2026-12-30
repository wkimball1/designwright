---
name: designwright-direction
description: Turn project evidence into an approved design direction.
license: MIT
---

# Designwright Direction

Use this skill to turn a user job, project evidence, and constraints into a reviewable design contract before implementation. It protects product-specific identity without treating a reference, a taste pack, or a familiar page pattern as a substitute for project evidence.

## When to use

Use it for greenfield identity, material brand or information-architecture change, a high-cost irreversible pattern, or any brief with two plausible structures that imply different user behavior. Use one direction for a constrained bug fix, a token-aligned routine state, or a component change already decided by current project memory.

## Procedure

1. State the job. Capture the named user, job to be done, critical journey, primary action, success behavior, content priorities, and any protected copy or behavior. Separate observed requirements from assumptions and hypotheses.
2. Read the project record. Use current human decisions, canonical project memory, verified components and tokens, responsive policy, accessibility policy, anti-references, and existing baselines as constraints. Do not replace local identity with a generic central style. When the project keeps a `STACK.md` (start from `templates/STACK.md`), check its eligibility table before any direction or `DESIGN.md` is locked: a direction must not depend on a `Blocked` runtime, and a `Conditional` one is carried as a named risk with its constraint. A missing stack record is an unknown, not permission.
3. Inspect references safely. Record source, owner or permission, allowed use, capture date, and sensitivity. Extract design DNA such as hierarchy, density, type roles, color roles, structure, responsive transformations, and interaction intent. Do not copy text, assets, logos, signature compositions, or pixels. When a brief names a product category or needs a comparable implementation, consult `catalog/catalog.json` and `catalog/README.md` for ideas and reference apps. Check `license` and `reuse` before opening source: MIT and Apache-2.0 code may be reused with attribution; AGPL-3.0-only apps are inspiration only; third-party assets keep their own licenses. Resolve a local checkout with `python tools/resolve_catalog_source.py` when `DESIGNWRIGHT_EVERYTHING_CHECKOUT`, `DESIGNWRIGHT_BUILDER_CHECKOUT`, or `catalog/local-checkouts.json` is set; otherwise use the public pinned and current links. When using an external `DESIGN.md` collection as comparative research, follow [`references/comparative-reference-intake.md`](references/comparative-reference-intake.md): curate a small role-based packet, record only original principle-level observations, and preserve a project-specific transformation for every adopted signal. When `DESIGN_LIBRARY_URL` and `AGENT_API_TOKEN` are both set, the optional Carbon Index hook in [`references/carbon-index-hook.md`](references/carbon-index-hook.md) may query taste and interactions; if either value is missing or the request fails, fall back to local `kits/` and `recipes/` with no error.
4. Choose the theme mode, not a stall. For an unbranded new project, pick the app profile from `profiles/` and auto-select its default Base Kit from `kits/`. Do not pause to ask the owner to pick from two or three visual directions. Use **Kit Remix** when the owner wants a palette, type, or density swap on a kit. Use **Creative Theme** when the domain needs an original theme synthesized from scratch. Validate every kit, remix, or creative theme with `python tools/validate_theme.py` before UI code is written. For a material information-architecture decision, still explain the structure in the contract. Never manufacture alternatives after a direction has already been approved merely to create churn. For a big redesign, offer the optional divergent mode in [`references/divergent-redesign-mode.md`](references/divergent-redesign-mode.md) when its triggers fit; never start it unasked; on a no, continue here. When two directions stay close and the owner is unsure, offer the optional side by side from `designwright-verify-visual`.
5. Write the direction as a contract. Include thesis, user and product fit, profile, theme mode, kit or custom name, information hierarchy, content and state behavior, semantic type/color/spacing/geometry roles, responsive transformations, interaction and accessibility invariants from `rules/invariants.md`, active patterns from `patterns/patterns.json`, component-source plan, evidence gates, risks, and what must remain unchanged. Work in two passes: settle hierarchy, content, and state behavior first (skeleton pass), then assign semantic type, color, spacing, and geometry roles (aesthetic pass). Fill the five-line header in `templates/DESIGN.md`.
6. Apply the component policy. Name the capability needs rather than jumping to a component brand. Plan discovery in `project-local -> approved private -> approved curated external -> new` order and leave unresolved selection as an explicit decision, not a hidden assumption.
7. Make reference transformations visible. When a reference materially informs the proposal, name product-specific content or IA, project token or component mapping, and at least one distinct structural or interaction choice. These transformations are evidence of adaptation, not permission to clone.
8. Request approval at the right boundary. A human or project owner approves identity, protected invariants, external references, new primitives, and baseline intent. An unbranded Base Kit pick is recorded and may proceed; the owner can override it later. Do not implement source code, install a dependency, or imply renderer support from a direction document.

## Direction contract

Return a selected or proposed contract containing:

- user, job, journey, goal, primary action, and success measure;
- profile, theme mode, kit or custom name, direction ID, revision, thesis, rationale, and alternatives considered with why each was rejected;
- hierarchy, content states, semantic system, responsive rules, and accessibility invariants;
- component needs and ordered source policy;
- reference records, permitted-use labels, extracted DNA, and non-cloning transformations;
- evidence required to accept the result;
- assumptions, unresolved questions, risks, and unchanged requirements;
- approver and status: proposed, selected, superseded, or deferred.

A selected direction is a design decision, not production approval. A target-family label does not prove that a renderer or adapter exists.

## Quality checks

Reject a direction that is generic without a project reason, matches an anti-cliché ban in the project's `DESIGN.md` (start from `templates/DESIGN.md`) without a brief or project-record reason, uses a cream-paper serif look or purple-gradient SaaS blobs without a brief, uses a text-button theme toggle, contradicts current project memory without an explicit decision, hides an external source, relies on an unapproved component, silently weakens an accessibility or responsive requirement, ships a theme that failed `tools/validate_theme.py`, or omits how the critical user action will be verified. Prefer a reversible, bounded slice over a broad visual rewrite.

## Verification

Another agent should be able to implement the approved slice without inventing hierarchy, tokens, states, components, or acceptance criteria. The contract must identify evidence for every material claim and must leave no unresolved decision disguised as a visual preference.
