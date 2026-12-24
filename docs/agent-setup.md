# Agent setup

Copy one or more of these snippets into a product repository after Designwright is installed. Point the agent at the Designwright checkout if the kits, recipes, and tools are not already in the project.

See the [README](../README.md) for install, update, and uninstall steps.

## CLAUDE.md snippet

Paste into the project's `CLAUDE.md`:

```markdown
## Designwright

For any UI task, read the project `DESIGN.md` first. If it is missing, run `designwright-direction` before writing UI code.
Then run `designwright-ui-loop`. Consult Designwright `kits/README.md` and `recipes/index.json`.
Select components in this order: project-local -> approved private -> approved curated external -> new.
Use `--line-subtle` for structural hairlines and `--line` only for interactive control outlines.
Never style a bare global `button` with a box border. Keep theme toggles as a small icon or in settings.
On theme changes, run `python tools/validate_theme.py` against the kit or `theme.json`.
Before opening a PR, run `page-checks.js` at 390px, 1440px, and 2560px, and inspect rendered desktop and mobile screenshots for border clutter, realistic sample data, and mobile touch ergonomics.
```

## AGENTS.md snippet

Paste into the project's `AGENTS.md` for Codex, Cursor, and other coding agents:

```markdown
## Designwright

UI work follows Designwright. Read `DESIGN.md` first, or run `designwright-direction` if it is missing.
Then run `designwright-ui-loop` and consult `kits/README.md` and `recipes/index.json`.
Component precedence: project-local -> approved private -> approved curated external -> new.
`--line-subtle` is for structural hairlines. `--line` is only for interactive control outlines.
Do not put a box border on a bare global `button`. Theme toggles are a small icon or a settings control.
Validate theme changes with `python tools/validate_theme.py`.
Before a PR, run `page-checks.js` at 390px, 1440px, and 2560px and inspect desktop and mobile screenshots.
```

## Cursor rule snippet

Save as `.cursor/rules/designwright.mdc`:

```markdown
---
description: Designwright UI loop, tokens, and visual checks
globs: "**/*.{tsx,jsx,ts,js,vue,svelte,css,scss,html}"
alwaysApply: false
---

Read the project DESIGN.md first, or run designwright-direction if it is missing.
Then run designwright-ui-loop and consult kits/README.md and recipes/index.json.
Component precedence: project-local -> approved private -> approved curated external -> new.
Use --line-subtle for structural hairlines and --line only for interactive control outlines.
Never style a bare global button with a box border. Keep theme toggles as a small icon or in settings.
Run tools/validate_theme.py when kit.json or theme.json changes.
Before a PR, run page-checks.js at 390px, 1440px, and 2560px and inspect desktop and mobile screenshots.
```

## Optional lightweight hooks

A Claude Code `PostToolUse` hook can re-validate a theme when `kit.json` or `theme.json` is edited. Keep this hook cheap. Heavy headless-browser checks (`page-checks.js`, screenshot capture, viewport matrices) belong at pre-PR or task finish, not on every file edit.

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

Claude Code sends the edited path on stdin as `tool_input.file_path`. This hook needs `jq`. If `tools/validate_theme.py` lives in a Designwright checkout rather than the product repo, point the command at that checkout using a project-relative or documented tools path.

At task finish or before a PR, run the visual pass: `page-checks.js` at 390px, 1440px, and 2560px, then inspect rendered desktop and mobile screenshots.
