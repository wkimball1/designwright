# Designwright

Designwright is a skills-first design package for people and AI agents. It helps an agent map a project, choose a design direction, build UI from validated theme kits and offline recipes, then verify the result with screenshots, script checks, and an independent critique. Video direction and video critique use the same evidence-first loop.

Current version: **0.5.0** (`plugin.json`). The package uses the portable Agent Plugins v1 format and ships Agent Skills that Claude Code, GitHub Copilot, Codex, Cursor, and other Agent Skills clients can load. It does not select a renderer, change a product repository, or claim public name, trademark, domain, or package-name clearance.

**Start here**

- [What's included](#whats-included)
- [Install](#install)
- [How to use](#how-to-use)
- [Copy into your repo: CLAUDE.md, Copilot instructions, AGENTS.md, Cursor rules & hooks](docs/agent-setup.md)
- [Update and uninstall](#update-and-uninstall)
- [Repository layout and local validation](#repository-layout-and-local-validation)

## What's included

| Piece | Where | What it is |
| :--- | :--- | :--- |
| 10 portable Agent Skills | [`skills/`](skills/) | Init, direction, component selection, UI loop, visual verification, data density, evidence loop, independent critique, video direction, and video critique |
| 6 light/dark theme kits | [`kits/README.md`](kits/README.md) | Crisp Utility, Dark Technical, Warm Editorial, Bold Marketing, Playful Consumer, and Signal Workbench |
| 22 offline UX recipes | [`recipes/README.md`](recipes/README.md), [`recipes/preview.html`](recipes/preview.html) | Self-contained HTML examples. Open the preview in any browser with no build step |
| App profiles | [`profiles/`](profiles/) | `marketing-site`, `internal-b2b-tool`, `consumer-mobile-app`, `operational-workbench` |
| Invariants | [`rules/invariants.md`](rules/invariants.md) | Pass/fail UX and UI outcomes, plus operational-workbench rules |
| Theme and visual validators | [`tools/validate_theme.py`](tools/validate_theme.py), [`skills/designwright-verify-visual/scripts/page-checks.js`](skills/designwright-verify-visual/scripts/page-checks.js) | WCAG AA, surface separation, anti-slop, and in-browser page measurements |

Skills are discovered from the immediate child directories of `skills/`. Each skill is a folder with `SKILL.md` plus any `references/` or `scripts/` it needs.

### The ten skills

- `designwright-init` maps a project and proposes metadata without editing product code.
- `designwright-direction` turns project evidence and user goals into an approved design direction. Unbranded new projects auto-pick a Base Kit from the app profile. Kit Remix and Creative Theme are the other two theme modes. An optional divergent mode remains for big redesigns.
- `designwright-component-intelligence` records ordered, evidence-backed component selection.
- `designwright-ui-loop` runs the UI build conveyor: surface mode, profile, theme mode, UX spec, component selection, runtime parity gate, craft gate, independent critique, visual verification, decision log.
- `designwright-verify-visual` verifies built UI with real browser screenshots at the viewport matrix. It uses the client's Playwright MCP (or equivalent) and bundles no renderer. Desktop surfaces use a non-browser profile. `page-checks.js` runs by default in the agent's own browser.
- `designwright-data-density` keeps data-dense screens production-ready: tables, states, scale, charts, keyboard access.
- `designwright-evidence-loop` runs the bounded design-to-verification workflow.
- `designwright-independent-critique` gives a separate reviewer a structured critique and closure contract.
- `designwright-video-direction` turns approved research and channel evidence into a provider-agnostic video production contract.
- `designwright-video-critique` independently reviews rendered audiovisual evidence with timestamped findings and verifier handoff.

## Install

Review an immutable Git commit before you install. Clone [https://github.com/wkimball1/designwright](https://github.com/wkimball1/designwright), pin that commit, then copy the ten `skills/designwright-*` folders into the client's skills directory. Copy each whole skill folder, not only `SKILL.md`. Keep the checkout available so the agent can read `kits/`, `recipes/`, `profiles/`, `rules/`, `templates/`, and `tools/`.

```bash
git clone https://github.com/wkimball1/designwright.git
cd designwright
git checkout <reviewed-commit>
```

`<reviewed-commit>` is the full 40-character SHA you reviewed. The examples below assume this checkout sits beside the product repository as `../designwright`. Adjust the path if you cloned it elsewhere.

| Client | Project skills | User skills | Project instructions |
| :--- | :--- | :--- | :--- |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `CLAUDE.md` |
| GitHub Copilot | `.github/skills/` | `~/.copilot/skills/` | `.github/copilot-instructions.md` |
| Codex | `.agents/skills/` | `~/.codex/skills/` or `~/.agents/skills/` | `AGENTS.md` |
| Cursor | `.cursor/skills/` | `~/.cursor/skills/` | `.cursor/rules/designwright.mdc` |

Then paste the matching snippet from [`docs/agent-setup.md`](docs/agent-setup.md).

### Claude Code

Project install, run from the product repository:

```bash
mkdir -p .claude/skills
cp -R ../designwright/skills/designwright-* .claude/skills/
```

User install, available in every local project:

```bash
mkdir -p ~/.claude/skills
cp -R ../designwright/skills/designwright-* ~/.claude/skills/
```

Add the Designwright section from [`docs/agent-setup.md`](docs/agent-setup.md) to the project's `CLAUDE.md`. An optional `PostToolUse` hook in that file can re-run `validate_theme.py` when `kit.json` or `theme.json` changes.

### GitHub Copilot

Project install, run from the product repository:

```bash
mkdir -p .github/skills
cp -R ../designwright/skills/designwright-* .github/skills/
```

User install for Copilot CLI and local agent sessions:

```bash
mkdir -p ~/.copilot/skills
cp -R ../designwright/skills/designwright-* ~/.copilot/skills/
```

Copilot also discovers project skills in `.claude/skills/` and `.agents/skills/`. Add the Designwright section from [`docs/agent-setup.md`](docs/agent-setup.md) to `.github/copilot-instructions.md`. Optional path-specific rules belong in `.github/instructions/designwright.instructions.md`.

### Codex

Project install, run from the product repository:

```bash
mkdir -p .agents/skills
cp -R ../designwright/skills/designwright-* .agents/skills/
```

User install:

```bash
mkdir -p ~/.codex/skills
cp -R ../designwright/skills/designwright-* ~/.codex/skills/
```

Current Codex releases also load user skills from `~/.agents/skills/`. Add the Designwright section from [`docs/agent-setup.md`](docs/agent-setup.md) to the project's `AGENTS.md`.

### Cursor

Project install, run from the product repository:

```bash
mkdir -p .cursor/skills .cursor/rules
cp -R ../designwright/skills/designwright-* .cursor/skills/
```

User install:

```bash
mkdir -p ~/.cursor/skills
cp -R ../designwright/skills/designwright-* ~/.cursor/skills/
```

Save the Cursor rule from [`docs/agent-setup.md`](docs/agent-setup.md) as `.cursor/rules/designwright.mdc`. Cursor also discovers project skills in `.agents/skills/`.

### Offline 22-recipe showcase

Open [`recipes/preview.html`](recipes/preview.html) directly in any browser. There is no build step, and the page works offline. Switch kits and light/dark theme from the showcase chrome.

### Optional: Hermes

Hermes can install this repository as a portable Agent Plugins v1 package. Use this path only when you already run Hermes. Review an immutable commit first, install it disabled, read the package back with Plugin Doctor, then enable it:

```bash
hermes plugins install https://github.com/wkimball1/designwright.git --ref <reviewed-commit> --no-enable
hermes plugins doctor --ci <installed-package-directory>
hermes plugins enable designwright
```

`--ref` takes the full 40-character commit SHA. `--no-enable` keeps the plugin disabled until you choose to turn it on. The package does not request tool overrides or any extra capability. The installed package usually lives under `~/.hermes/plugins/designwright`.

## How to use

Copy the project snippets from **[docs/agent-setup.md](docs/agent-setup.md)** into your repo: `CLAUDE.md`, `.github/copilot-instructions.md`, `AGENTS.md`, Cursor rules, and optional hooks.

### Workflow

1. **Init.** Run `designwright-init` when the project has no `.design/project.json`, or when routes, tokens, components, or ownership are uncertain. Inventory first. Propose writes; do not edit product code yet.
2. **Direction.** Run `designwright-direction`. Read the project's `DESIGN.md` if it exists. If it is missing, write one from `templates/DESIGN.md` after the theme mode is chosen. Pick the app profile from `profiles/`. Unbranded new projects auto-pick that profile's Base Kit. Validate the kit, remix, or creative theme with `python tools/validate_theme.py` before UI code is written.
3. **UI loop.** Run `designwright-ui-loop`. Write the UX spec from `templates/UX_SPEC.md`. Select components in this order: `project-local -> approved private -> approved curated external -> new`. Prefer patterns from `patterns/patterns.json` and recipes from `recipes/index.json`. Use `--line-subtle` for structural hairlines and `--line` only for interactive control outlines. Keep theme toggles as a small sun/moon icon or a settings control.
4. **Visual verification and independent critique.** Run `designwright-verify-visual` and `designwright-independent-critique`. Capture required states at 390px, 768px, 1440px, and 2560px, in light and dark when the product supports themes. Run `page-checks.js` in the agent's browser. Inspect rendered desktop and mobile screenshots for border clutter, realistic sample data, and mobile touch ergonomics. Fix accepted findings, then log the decision in `.design/decisions.md`.

Treat screenshots as evidence that still needs interaction, inspection, and independent critique. Material work separates implementer, critic, and verifier roles.

### Example prompts

- "Map this repo with Designwright Init. Do not edit product code. Report routes, tokens, components, and unknowns."
- "This is an unbranded internal admin tool. Run Designwright Direction, pick the internal-b2b-tool profile and its Base Kit, and draft DESIGN.md."
- "Build the settings page with the UI loop. Reuse local components first. Use the overlay-dialog and toast-feedback recipes where they fit."
- "Verify the new dashboard at 390, 768, 1440, and 2560 in light and dark. Run page-checks.js, then have a separate reviewer critique the screenshots."
- "Open recipes/preview.html, compare the command palette and data table recipes against our current UI, and tell me which patterns fit."

### For AI agents

| Need | Open |
| :--- | :--- |
| Theme kits, modes, and token roles | [`kits/README.md`](kits/README.md) |
| Recipe catalog | [`recipes/index.json`](recipes/index.json) |
| When to use each recipe | [`recipes/README.md`](recipes/README.md) |
| App profiles | [`profiles/`](profiles/) |
| Pass/fail invariants | [`rules/invariants.md`](rules/invariants.md) |
| STACK, DESIGN, UX spec, tokens | [`templates/`](templates/) |
| Theme contrast and anti-slop checks | [`tools/validate_theme.py`](tools/validate_theme.py) |
| Project setup snippets | [`docs/agent-setup.md`](docs/agent-setup.md) |
| Patterns | [`patterns/patterns.json`](patterns/patterns.json) |
| UX rubric | [`rubrics/ux-rubric.md`](rubrics/ux-rubric.md) |

Project identity, canonical design memory, local components, tokens, constraints, and human decisions outrank central guidance.

## Update and uninstall

### Update to a newer reviewed commit

Updating is another reviewed installation decision. Fetch the new reviewed commit in the Designwright checkout, then copy the ten `skills/designwright-*` directories over the installed copies. Replace the whole skill folders so `references/` and `scripts/` stay in sync. Refresh any Designwright snippet in `CLAUDE.md`, `.github/copilot-instructions.md`, `AGENTS.md`, or `.cursor/rules/designwright.mdc` if the setup doc changed.

```bash
git -C ../designwright fetch https://github.com/wkimball1/designwright.git
git -C ../designwright checkout <new-reviewed-commit>
```

Then repeat the copy command for the client you installed:

```bash
cp -R ../designwright/skills/designwright-* .claude/skills/
cp -R ../designwright/skills/designwright-* .github/skills/
cp -R ../designwright/skills/designwright-* .agents/skills/
cp -R ../designwright/skills/designwright-* .cursor/skills/
```

Use the destination that matches the original install, including a user skills folder such as `~/.claude/skills/`, `~/.copilot/skills/`, `~/.codex/skills/`, or `~/.cursor/skills/`.

### Uninstall / Removal

Delete the ten copied `designwright-*` skill folders from the project or user skills directory you used. Remove any Designwright snippet you added to `CLAUDE.md`, `.github/copilot-instructions.md`, `.github/instructions/designwright.instructions.md`, `AGENTS.md`, or `.cursor/rules/designwright.mdc`. Project-owned files such as `DESIGN.md`, `STACK.md`, and `UX_SPEC.md` stay untouched unless you choose to delete them.

**Claude Code**

```bash
rm -rf .claude/skills/designwright-*
rm -rf ~/.claude/skills/designwright-*
```

Then delete the Designwright section from `CLAUDE.md`, and remove the optional theme-validation hook from `.claude/settings.json` if you added one.

**GitHub Copilot**

```bash
rm -rf .github/skills/designwright-*
rm -rf ~/.copilot/skills/designwright-*
```

Then delete the Designwright section from `.github/copilot-instructions.md` and remove `.github/instructions/designwright.instructions.md` if you added it.

**Codex**

```bash
rm -rf .agents/skills/designwright-*
rm -rf ~/.codex/skills/designwright-*
rm -rf ~/.agents/skills/designwright-*
```

Then delete the Designwright section from `AGENTS.md`.

**Cursor**

```bash
rm -rf .cursor/skills/designwright-*
rm -rf ~/.cursor/skills/designwright-*
rm -f .cursor/rules/designwright.mdc
```

### Optional: Hermes

Pinned Hermes installs stay on the reviewed SHA. To update, review the new commit, then reinstall it disabled, doctor it, and enable it:

```bash
hermes plugins install https://github.com/wkimball1/designwright.git --force --ref <new-reviewed-commit> --no-enable
hermes plugins doctor --ci <installed-package-directory>
hermes plugins enable designwright
```

To turn the plugin off or remove it:

```bash
hermes plugins disable designwright
hermes plugins remove designwright
```

`disable` turns the plugin off and leaves the files in place. `remove` (also `uninstall`) deletes the installed plugin. You can also delete the installed package directory, usually `~/.hermes/plugins/designwright`, after disabling it.

## Repository layout and local validation

```text
plugin.json                 portable Agent Plugins v1 manifest (0.5.0)
skills/                     ten Agent Skills
kits/                       six light/dark theme kits
recipes/                    22 offline recipes, index, and preview.html
profiles/                   four app profiles
rules/                      UX and UI invariants
patterns/                   pattern catalog with when_to_use / avoid_when
templates/                  STACK.md, DESIGN.md, UX_SPEC.md, token template
rubrics/                    UX rubric
tools/                      local validators and theme helpers
docs/                       agent setup, maintenance, taste ledger, Video Studio
```

Run these commands from the repository root before sharing or installing the package:

```bash
git clone https://github.com/wkimball1/designwright.git
cd designwright
python -m pip install -r tools/requirements.txt
python tools/validate_portable_plugin.py
python tools/test_validate_portable_plugin.py
python tools/validate_v03_additions.py
python tools/validate_theme.py kits/crisp-utility
python tools/validate_theme.py kits/dark-technical
python tools/validate_theme.py kits/warm-editorial
python tools/validate_theme.py kits/bold-marketing
python tools/validate_theme.py kits/playful-consumer
python tools/validate_theme.py kits/signal-workbench
```

`page-checks.js` is not a Python command. Load `skills/designwright-verify-visual/scripts/page-checks.js` in the agent's browser and call `window.designwrightPageChecks()` at 390px, 768px, 1440px, and 2560px. See `skills/designwright-verify-visual/references/optional-tests.md`.

The portable validator checks the manifest, the exact ten skills, YAML frontmatter, portable skill rules, resolving skill links, and the absence of MCP, native-plugin, and workflow files. `validate_v03_additions.py` checks the contract templates, profiles, kits, patterns, recipes, preview, invariants, UX rubric, and `page-checks.js`. `validate_theme.py` checks WCAG AA contrast, light/dark surface separation, and anti-slop rules. All of these checks run locally. This repository adds no GitHub Actions workflow, and UI script checks run in the agent's browser rather than in GitHub Actions.

See [`docs/maintenance-and-growth-plan.md`](docs/maintenance-and-growth-plan.md) for per-project, monthly, and quarterly maintenance.

## Package boundary

The package is a portable Agent Skills toolkit. It contains no MCP server, native Hermes `plugin.yaml`, Python tool handler, remote service, credential, telemetry, or client-specific extension. The only portable component type shipped is Agent Skills.

Component discovery always follows:

`project-local -> approved private -> approved curated external -> new`

A later tier cannot bypass a qualified earlier tier. New implementation requires evidence that no qualified candidate exists and explicit approval.

This repository is the reusable design-intelligence package. A separate product repository may later provide an editable renderer or environment. Designwright does not control it, modify it, or ship its source, prompts, UI, or assets. Existing project governance remains the authority for approvals, QA, merge, release, deployment, credentials, and spend.

## Evidence-first operating model

Use the skills as a bounded sequence rather than as a visual-theme generator:

1. Inventory the project and state uncertainty before proposing writes.
2. Frame the user job, project identity, constraints, and approved references.
3. Search component sources in precedence order and record rejected candidates.
4. Implement only an approved, bounded slice.
5. Run the real app or fixture, exercise the critical path, capture required states, inspect runtime evidence, and critique independently.
6. Fix only accepted findings, then verify from clean instructions.

## Comparative external references

The Direction skill can use an owner-authorized external design-reference collection to inform a project-owned initial `DESIGN.md`. It does not import a brand system or turn a reference library into a theme selector.

- record an immutable source pin plus license/permission evidence before using it;
- fail closed if source provenance, authorship, or permission cannot be verified;
- retain only original, principle-level observations outside the target `DESIGN.md`;
- require project evidence, an original transformation, and an acceptance gate for every material influence;
- cap each reference to one adopted principle and at most one third of the packet's influence;
- require an independent, blind origin check before the resulting `DESIGN.md` can guide implementation.

See [`skills/designwright-direction/references/comparative-reference-intake.md`](skills/designwright-direction/references/comparative-reference-intake.md) for the complete protocol. It forbids reference-specific tokens, fonts, assets, copy, code, component APIs, signature layouts, and interaction patterns even when a project owner documents a separate broader right.

## Video Studio

Designwright includes two provider-agnostic video skills and keeps production engines external:

- `designwright-video-direction` creates the approved production, scene, shot, voice, evidence, privacy, and cost contract.
- `designwright-video-critique` independently evaluates rendered audio/video evidence and produces timestamped, bounded findings for a separate verifier.

The subsystem is specified in [`docs/video-studio/`](docs/video-studio/). It prefers qualified free/local capabilities before paid providers, keeps public publishing behind an explicit human boundary, and does not bundle a renderer, TTS engine, transcription engine, generative-media model, upload service, or provider credential.

Designwright decides what good looks like and verifies evidence. Replaceable external adapters perform production work.
