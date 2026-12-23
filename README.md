# Designwright Agent Plugins v1

Designwright is a skills-first package in the portable Agent Plugins v1 format. It carries reusable design and video-direction workflows without selecting a renderer, changing a product repository, or claiming public name, trademark, domain, or package-name clearance.

## Package boundary

This package provides exactly ten portable Agent Skills:

- `designwright-init` maps a project and proposes metadata without editing product code.
- `designwright-direction` turns project evidence and user goals into an approved design direction. Unbranded new projects auto-pick a Base Kit from the app profile instead of stalling on a 2-3 direction picker. Kit Remix and Creative Theme are the other two theme modes. An optional divergent mode remains for big redesigns (two independent designers, cross-critique, a blind deciding reviewer).
- `designwright-component-intelligence` records ordered, evidence-backed component selection.
- `designwright-ui-loop` runs the standardized UI build conveyor: surface mode, profile, theme mode, UX spec, component selection, runtime parity gate, craft gate, independent critique, visual verification, decision log.
- `designwright-verify-visual` verifies built UI with real browser screenshots at the viewport matrix — it selects the client's Playwright MCP and bundles no renderer — plus a non-browser profile (window size, DPI, keyboard focus, offline/error, real fixture) for desktop surfaces. Script checks from `page-checks.js` run by default in the agent's own browser. Hands-on and side-by-side tests stay optional.
- `designwright-data-density` keeps data-dense screens production-ready: tables, states, scale, charts, keyboard access.
- `designwright-evidence-loop` runs the bounded design-to-verification workflow.
- `designwright-independent-critique` gives a separate reviewer a structured critique and closure contract.
- `designwright-video-direction` turns approved research and channel evidence into a provider-agnostic video production contract.
- `designwright-video-critique` independently reviews rendered audiovisual evidence with timestamped findings and verifier handoff.

Skills are discovered from the immediate child directories of `skills/`. The package contains no MCP server, native Hermes `plugin.yaml`, Python tool handler, remote service, credential, telemetry, or client-specific extension. The only portable component type shipped in v0.2.0 is Agent Skills.

The workflow is project-adaptive: project identity, canonical design memory, local components, tokens, constraints, and human decisions outrank central guidance. Component discovery always follows:

`project-local -> approved private -> approved curated external -> new`

A later tier cannot bypass a qualified earlier tier. New implementation requires evidence that no qualified candidate exists and explicit approval.

## Local-first validation

Run these commands from the repository root before sharing or installing the package:

```text
python -m pip install -r tools/requirements.txt
python tools/validate_portable_plugin.py
python tools/test_validate_portable_plugin.py
python tools/validate_v03_additions.py
python tools/validate_theme.py kits/crisp-utility
```

Optional, when a Hermes runtime is installed: `hermes plugins doctor --ci .`

The validator checks the manifest values, the exact ten skills, and the deliberate absence of MCP, native-plugin, and workflow files. It parses each skill's frontmatter as YAML, so a description with an unquoted colon fails instead of being split on the first colon. It also enforces the portable Agent Skills rules locally, so no runtime is required: only portable frontmatter keys, lowercase hyphenated names of at most 64 characters, descriptions of at most 1024 characters, relative links that resolve inside each skill, and no symlinks. The test command checks that behavior. `validate_v03_additions.py` checks that the v0.3 contract templates (`templates/STACK.md`, `templates/DESIGN.md`, `templates/UX_SPEC.md`), `docs/taste-ledger.md`, and `docs/maintenance-and-growth-plan.md` exist; that every `STACK.md` runtime row has an `Allowed`, `Conditional`, or `Blocked` status (or a placeholder) and the decision log is present; that `DESIGN.md` carries no reference URL and includes the five-line summary header; that the UX spec lists its required states; and that profiles, kits, patterns, recipes, invariants, the UX rubric, and `page-checks.js` are present and valid. `validate_theme.py` checks WCAG AA contrast, light/dark surface separation, and anti-slop rules for any kit or creative theme. See `docs/maintenance-and-growth-plan.md` for the per-project, monthly, and quarterly maintenance rhythms. The optional Hermes command additionally exercises an installed runtime's own portable-plugin validation. These checks are intended to run locally; this bootstrap intentionally adds no GitHub Actions workflow, and UI script checks likewise run in the agent's browser rather than in GitHub Actions.

## Install and enable with Hermes

Install a reviewed, immutable Git commit as a disabled portable plugin. Read the package back with Plugin Doctor before enabling it:

```text
hermes plugins install wkimball1/designwright --ref <reviewed-commit> --no-enable
hermes plugins doctor --ci <installed-package-directory>
hermes plugins enable designwright
```

`--ref <reviewed-commit>` and `--no-enable` are intentional. Installation, read-back, and enabling are separate decisions. The package does not request tool overrides or any additional capability. Updating a plugin is another reviewed installation decision; do not use a generic updater or assume marketplace/client refresh behavior.

## Comparative external references

The Direction skill can use an owner-authorized external design-reference collection to inform a project-owned initial `DESIGN.md`. It does not import a brand system or turn a reference library into a theme selector.

- record an immutable source pin plus license/permission evidence before using it;
- fail closed if source provenance, authorship, or permission cannot be verified;
- retain only original, principle-level observations outside the target `DESIGN.md`;
- require project evidence, an original transformation, and an acceptance gate for every material influence;
- cap each reference to one adopted principle and at most one third of the packet's influence;
- require an independent, blind origin check before the resulting `DESIGN.md` can guide implementation.

See `skills/designwright-direction/references/comparative-reference-intake.md` for the complete protocol. It forbids reference-specific tokens, fonts, assets, copy, code, component APIs, signature layouts, and interaction patterns even when a project owner documents a separate broader right.

## Designwright and Design Studio are separate

This repository is the reusable design-intelligence package. `wkimball1/Design-studio` is a separate product and future editable renderer/environment. Designwright does not control it, modify it, or ship its source, prompts, UI, or assets. Software Factory governance remains the authority for project orchestration, approvals, QA, merge, release, deployment, credentials, and spend.

## Evidence-first operating model

Use the skills as a bounded sequence rather than as a visual-theme generator:

1. Inventory the project and state uncertainty before proposing writes.
2. Frame the user job, project identity, constraints, and approved references.
3. Search component sources in precedence order and record rejected candidates.
4. Implement only an approved, bounded slice.
5. Run the real app or fixture, exercise the critical path, capture required states, inspect runtime evidence, and critique independently.
6. Fix only accepted findings, then verify from clean instructions.

A screenshot alone is not proof. Material work separates implementer, critic, and verifier roles, uses actionable evidence, and limits critique/fix churn.


## Video Studio foundation

Designwright v0.2.0 adds two provider-agnostic video skills while keeping production engines external:

- `designwright-video-direction` creates the approved production, scene, shot, voice, evidence, privacy, and cost contract.
- `designwright-video-critique` independently evaluates rendered audio/video evidence and produces timestamped, bounded findings for a separate verifier.

The subsystem is specified in `docs/video-studio/`. It prefers qualified free/local capabilities before paid providers, keeps public publishing behind an explicit human boundary, and does not bundle a renderer, TTS engine, transcription engine, generative-media model, upload service, or provider credential.

The existing evidence-first separation remains: Designwright decides what good looks like and verifies evidence; replaceable external adapters perform production work.
