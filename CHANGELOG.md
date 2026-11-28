# Changelog

## Unreleased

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
