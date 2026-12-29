# Agent setup

Copy one or more of these snippets into a product repository after Designwright is installed. Point the agent at the Designwright checkout if the kits, recipes, and tools are not already in the project.

Install from [https://github.com/wkimball1/designwright](https://github.com/wkimball1/designwright) with the client's marketplace commands, or with `npx skills add wkimball1/designwright`. `npx skills` installs the 10 `SKILL.md` folders under `skills/`. A full plugin or marketplace install, or a repo clone, also brings `kits/`, `recipes/`, `profiles/`, `rules/`, `catalog/`, and `tools/` locally. See the [README](../README.md) for install, update, and uninstall steps.

Manual clone fallback, if you copy skills yourself:

```bash
git clone https://github.com/wkimball1/designwright.git
cd designwright
git checkout <reviewed-commit>
```

## Claude Code

Install with `claude plugin marketplace add wkimball1/designwright` and `claude plugin install designwright@designwright`, or copy the ten `designwright-*` skill folders into `.claude/skills/` or `~/.claude/skills/`. Paste this into the project's `CLAUDE.md`:

```markdown
## Designwright

For any UI task, read the project `DESIGN.md` first.
If it is missing, run `designwright-direction` before writing UI code.
Then run `designwright-ui-loop`.
Consult Designwright `kits/README.md` and `recipes/index.json`.
When a brief names a product category, consult Designwright `catalog/README.md` and `catalog/catalog.json`.
Check catalog license and reuse before opening upstream source.
Select components in this order: project-local -> approved private -> approved curated external -> new.
Prefer patterns from `patterns/patterns.json` and recipes from `recipes/index.json`.
Use `--line-subtle` for structural hairlines and `--line` only for interactive control outlines.
Never style a bare global `button` with a box border.
Keep theme toggles as a small icon or in settings.
On theme changes, run `python tools/validate_theme.py` against the kit or `theme.json`.
Capture required states at 390px, 768px, 1440px, and 2560px, in light and dark when the product supports themes.
Before opening a PR, run `page-checks.js` at those viewports.
Inspect rendered desktop and mobile screenshots for border clutter, realistic sample data, and mobile touch ergonomics.
Fix accepted findings, then log the decision in `.design/decisions.md`.
Keep kits, recipes, profiles, rules, templates, catalog, and tools readable from the Designwright checkout.
Project `DESIGN.md`, `STACK.md`, and `UX_SPEC.md` outrank central guidance.
```

Optional lightweight `PostToolUse` hook for `validate_theme.py`. Keep this hook cheap. Heavy headless-browser checks belong at pre-PR or task finish, not on every file edit.

Example `.claude/settings.json` fragment:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "f=$(jq -r '.tool_input.file_path // empty'); case \"$f\" in *kit.json|*theme.json) python3 tools/validate_theme.py \"$f\" ;; esac"
          }
        ]
      }
    ]
  }
}
```

Claude Code sends the edited path on stdin as `tool_input.file_path`. This hook needs `jq`. If `tools/validate_theme.py` lives in a Designwright checkout rather than the product repo, point the command at that checkout using a project-relative tools path.

## GitHub Copilot

Install with `copilot plugin marketplace add wkimball1/designwright` and `copilot plugin install designwright@designwright`, or copy the ten `designwright-*` skill folders into `.github/skills/` or `~/.copilot/skills/`. Paste this into `.github/copilot-instructions.md`:

```markdown
## Designwright

UI work follows Designwright.
Read `DESIGN.md` first, or run `designwright-direction` if it is missing.
Then run `designwright-ui-loop`.
Consult `kits/README.md` and `recipes/index.json`.
When a brief names a product category, consult `catalog/README.md` and `catalog/catalog.json`.
Check catalog license and reuse before opening upstream source.
Component precedence: project-local -> approved private -> approved curated external -> new.
Prefer patterns from `patterns/patterns.json` and recipes from `recipes/index.json`.
`--line-subtle` is for structural hairlines. `--line` is only for interactive control outlines.
Do not put a box border on a bare global `button`.
Theme toggles are a small icon or a settings control.
Validate theme changes with `python tools/validate_theme.py`.
Capture required states at 390px, 768px, 1440px, and 2560px, in light and dark when the product supports themes.
Before a PR, run `page-checks.js` at those viewports and inspect desktop and mobile screenshots.
Fix accepted findings, then log the decision in `.design/decisions.md`.
Keep kits, recipes, profiles, rules, templates, catalog, and tools readable from the Designwright checkout.
Project `DESIGN.md`, `STACK.md`, and `UX_SPEC.md` outrank central guidance.
```

Optional path-specific instructions. Save as `.github/instructions/designwright.instructions.md`:

```markdown
---
applyTo: "**/*.{tsx,jsx,ts,js,vue,svelte,css,scss,html}"
---

Read the project DESIGN.md first, or run designwright-direction if it is missing.
Then run designwright-ui-loop.
Consult kits/README.md and recipes/index.json.
When a brief names a product category, consult catalog/README.md and catalog/catalog.json.
Check catalog license and reuse before opening upstream source.
Component precedence: project-local -> approved private -> approved curated external -> new.
Prefer patterns from patterns/patterns.json and recipes from recipes/index.json.
Use --line-subtle for structural hairlines and --line only for interactive control outlines.
Never style a bare global button with a box border.
Keep theme toggles as a small icon or in settings.
Run tools/validate_theme.py when kit.json or theme.json changes.
Capture required states at 390px, 768px, 1440px, and 2560px.
Before a PR, run page-checks.js at those viewports and inspect desktop and mobile screenshots.
Fix accepted findings, then log the decision in .design/decisions.md.
Keep kits, recipes, profiles, rules, templates, catalog, and tools readable from the Designwright checkout.
Project DESIGN.md, STACK.md, and UX_SPEC.md outrank central guidance.
```

## Codex

Install with `codex plugin marketplace add wkimball1/designwright` and `codex plugin add designwright@designwright`, or with `npx skills add wkimball1/designwright`. You can also copy the ten `designwright-*` skill folders into `.agents/skills/`, `~/.codex/skills/`, or `~/.agents/skills/`. Paste this into the project's `AGENTS.md`:

```markdown
## Designwright

UI work follows Designwright.
Read `DESIGN.md` first, or run `designwright-direction` if it is missing.
Then run `designwright-ui-loop`.
Consult `kits/README.md` and `recipes/index.json`.
When a brief names a product category, consult `catalog/README.md` and `catalog/catalog.json`.
Check catalog license and reuse before opening upstream source.
Component precedence: project-local -> approved private -> approved curated external -> new.
Prefer patterns from `patterns/patterns.json` and recipes from `recipes/index.json`.
`--line-subtle` is for structural hairlines. `--line` is only for interactive control outlines.
Do not put a box border on a bare global `button`.
Theme toggles are a small icon or a settings control.
Validate theme changes with `python tools/validate_theme.py`.
Capture required states at 390px, 768px, 1440px, and 2560px, in light and dark when the product supports themes.
Before a PR, run `page-checks.js` at those viewports and inspect desktop and mobile screenshots.
Fix accepted findings, then log the decision in `.design/decisions.md`.
Keep kits, recipes, profiles, rules, templates, catalog, and tools readable from the Designwright checkout.
Project `DESIGN.md`, `STACK.md`, and `UX_SPEC.md` outrank central guidance.
```

## Cursor

Install from [https://github.com/wkimball1/designwright](https://github.com/wkimball1/designwright) as a plugin or marketplace, or with `npx skills add wkimball1/designwright`. You can also copy the ten `designwright-*` skill folders into `.cursor/skills/` or `~/.cursor/skills/`. Save this as `.cursor/rules/designwright.mdc`:

```markdown
---
description: Designwright UI loop, tokens, and visual checks
globs: "**/*.{tsx,jsx,ts,js,vue,svelte,css,scss,html}"
alwaysApply: false
---

Read the project DESIGN.md first, or run designwright-direction if it is missing.
Then run designwright-ui-loop.
Consult kits/README.md and recipes/index.json.
When a brief names a product category, consult catalog/README.md and catalog/catalog.json.
Check catalog license and reuse before opening upstream source.
Component precedence: project-local -> approved private -> approved curated external -> new.
Prefer patterns from patterns/patterns.json and recipes from recipes/index.json.
Use --line-subtle for structural hairlines and --line only for interactive control outlines.
Never style a bare global button with a box border.
Keep theme toggles as a small icon or in settings.
Run tools/validate_theme.py when kit.json or theme.json changes.
Capture required states at 390px, 768px, 1440px, and 2560px.
Before a PR, run page-checks.js at those viewports and inspect desktop and mobile screenshots.
Fix accepted findings, then log the decision in .design/decisions.md.
Keep kits, recipes, profiles, rules, templates, catalog, and tools readable from the Designwright checkout.
Project DESIGN.md, STACK.md, and UX_SPEC.md outrank central guidance.
```

At task finish or before a PR, run the visual pass: `page-checks.js` at 390px, 1440px, and 2560px, then inspect rendered desktop and mobile screenshots.
