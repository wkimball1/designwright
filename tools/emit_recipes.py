#!/usr/bin/env python3
"""Write offline coded recipes. Run from the repo root when regenerating recipes."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

RECIPES = [
    {
        "slug": "overlay-dialog",
        "title": "Modal dialog",
        "invariants": ["overlay-dismissal", "focus-return", "keyboard-navigation", "named-controls"],
        "states": ["open", "closed"],
    },
    {
        "slug": "side-drawer",
        "title": "Side drawer",
        "invariants": ["overlay-dismissal", "focus-return", "keyboard-navigation"],
        "states": ["open", "closed"],
    },
    {
        "slug": "toast-feedback",
        "title": "Toast feedback",
        "invariants": ["action-feedback", "named-controls"],
        "states": ["success", "error"],
    },
    {
        "slug": "inline-validation",
        "title": "Inline validation",
        "invariants": ["action-feedback", "keyboard-navigation"],
        "states": ["invalid", "valid"],
    },
    {
        "slug": "empty-state",
        "title": "Empty state",
        "invariants": ["action-feedback", "visual-hierarchy"],
        "states": ["empty", "filtered-empty"],
    },
    {
        "slug": "download-export",
        "title": "Download and export",
        "invariants": ["action-feedback", "named-controls"],
        "states": ["idle", "loading", "success", "error"],
    },
    {
        "slug": "icon-theme-toggle",
        "title": "Icon theme toggle",
        "invariants": ["theme-toggle", "named-controls", "wcag-aa-contrast"],
        "states": ["light", "dark"],
    },
    {
        "slug": "skeleton-loading",
        "title": "Skeleton loading",
        "invariants": ["action-feedback"],
        "states": ["loading", "loaded"],
    },
    {
        "slug": "error-retry",
        "title": "Error with retry",
        "invariants": ["action-feedback", "keyboard-navigation"],
        "states": ["error", "retrying", "recovered"],
    },
    {
        "slug": "settings-theme",
        "title": "Theme in settings",
        "invariants": ["theme-toggle", "named-controls"],
        "states": ["light", "dark"],
    },
    {
        "slug": "side-by-side-evidence",
        "title": "Side-by-side evidence",
        "invariants": ["visual-hierarchy", "keyboard-navigation"],
        "states": ["ready", "loading", "empty", "error"],
        "level": "L2",
    },
    {
        "slug": "bulk-action-bar",
        "title": "Contextual bulk-action bar",
        "invariants": ["action-feedback", "keyboard-navigation", "named-controls", "visual-hierarchy"],
        "states": ["idle", "selected", "all-selected"],
        "handcrafted": True,
    },
    {
        "slug": "undo-snackbar",
        "title": "Reversible undo snackbar",
        "invariants": ["action-feedback", "keyboard-navigation", "named-controls"],
        "states": ["ready", "archived", "undone", "expired"],
        "handcrafted": True,
    },
    {
        "slug": "command-palette",
        "title": "Command palette",
        "invariants": ["keyboard-navigation", "named-controls", "focus-return", "overlay-dismissal"],
        "states": ["closed", "open", "filtered", "empty"],
        "handcrafted": True,
    },
    {
        "slug": "mobile-bottom-sheet",
        "title": "Mobile bottom sheet",
        "invariants": ["overlay-dismissal", "focus-return", "keyboard-navigation", "named-controls"],
        "states": ["closed", "open"],
        "handcrafted": True,
    },
    {
        "slug": "onboarding-checklist",
        "title": "Progressive onboarding checklist",
        "invariants": ["action-feedback", "keyboard-navigation", "named-controls", "visual-hierarchy"],
        "states": ["in-progress", "complete", "dismissed"],
        "handcrafted": True,
    },
    {
        "slug": "filter-chips-recovery",
        "title": "Active filter chips and zero-results recovery",
        "invariants": ["action-feedback", "keyboard-navigation", "named-controls"],
        "states": ["filtered", "zero-results", "cleared"],
        "handcrafted": True,
    },
    {
        "slug": "destructive-confirm",
        "title": "Blast-radius destructive confirm",
        "invariants": ["overlay-dismissal", "focus-return", "keyboard-navigation", "named-controls"],
        "states": ["closed", "confirm", "typed-confirm", "cancelled"],
        "handcrafted": True,
    },
    {
        "slug": "inline-edit-autosave",
        "title": "Inline edit and quiet auto-save",
        "invariants": ["action-feedback", "keyboard-navigation", "named-controls"],
        "states": ["read", "editing", "saving", "saved", "error"],
        "handcrafted": True,
    },
    {
        "slug": "data-table-workbench",
        "title": "Operational data table",
        "invariants": ["keyboard-navigation", "named-controls", "visual-hierarchy"],
        "states": ["ready", "sorted", "selected", "compact", "comfortable"],
        "level": "L2",
        "handcrafted": True,
    },
    {
        "slug": "record-file-compare",
        "title": "Profile, file, and record compare",
        "invariants": ["visual-hierarchy", "keyboard-navigation", "named-controls"],
        "states": ["split", "unified", "diffs-only", "flagged"],
        "level": "L2",
        "handcrafted": True,
    },
    {
        "slug": "code-diff-viewer",
        "title": "Code comparison diff viewer",
        "invariants": ["visual-hierarchy", "keyboard-navigation", "named-controls"],
        "states": ["split", "unified", "collapsed", "expanded"],
        "level": "L2",
        "handcrafted": True,
    },
]

SHELL = """<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} recipe</title>
  <style>
    :root, [data-theme="light"] {{
      --surface: #f3f5f7; --surface-raised: #ffffff; --ink: #12161c; --ink-secondary: #3a4554;
      --accent: #0b57d0; --accent-ink: #ffffff; --line: #7d8b9a; --danger: #b42318; --success: #0b6b38;
      --ix-accent: #0b57d0; --ix-bg: #f3f5f7; --ix-fg: #12161c; --ix-muted: #3a4554;
      --ix-danger: #b42318; --ix-ok: #0b6b38; --ix-radius: 4px; --ix-space: 12px;
      --ix-duration: 120ms; --ix-ease: ease-out;
    }}
    [data-theme="dark"] {{
      --surface: #10151c; --surface-raised: #1a212b; --ink: #e8eef6; --ink-secondary: #b7c2d0;
      --accent: #7eb0ff; --accent-ink: #071018; --line: #6b7c90; --danger: #ff8a80; --success: #5dcea0;
      --ix-accent: #7eb0ff; --ix-bg: #10151c; --ix-fg: #e8eef6; --ix-muted: #b7c2d0;
      --ix-danger: #ff8a80; --ix-ok: #5dcea0; --ix-radius: 4px; --ix-space: 12px;
      --ix-duration: 120ms; --ix-ease: ease-out;
    }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font: 14px/1.45 'IBM Plex Sans', system-ui, sans-serif; background: var(--ix-bg); color: var(--ix-fg); }}
    main {{ max-width: 720px; margin: 0 auto; padding: 24px; }}
    main.split {{ max-width: none; }}
    main.split > p, main.split > h1 {{ max-width: 75ch; }}
    .split-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: var(--ix-space); }}
    .split-grid p {{ max-width: 75ch; }}
    @media (max-width: 800px) {{ .split-grid {{ grid-template-columns: 1fr; }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; transition: none !important; }} }}
    h1 {{ font-size: 20px; margin: 0 0 12px; }}
    button, input, select {{ font: inherit; }}
    button, input, select {{ min-height: 44px; }}
    button {{ padding: 0 12px; border: 1px solid var(--line); background: var(--surface-raised); color: var(--ink); border-radius: 4px; }}
    button.primary {{ background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }}
    button:focus-visible, input:focus-visible, select:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 2px; }}
    .icon-btn {{ width: 44px; min-width: 44px; padding: 0; display: inline-grid; place-items: center; }}
    .muted {{ color: var(--ink-secondary); }}
    .error {{ color: var(--danger); }}
    .ok {{ color: var(--success); }}
    .backdrop {{ position: fixed; inset: 0; background: rgb(0 0 0 / 0.45); }}
    .dialog, .drawer {{ position: fixed; background: var(--surface-raised); color: var(--ink); border: 1px solid var(--line); padding: 16px; }}
    .dialog {{ inset: 20% 16px auto; max-width: 420px; margin: auto; }}
    .drawer {{ top: 0; right: 0; bottom: 0; width: min(360px, 100%); }}
    .toast {{ position: fixed; right: 16px; bottom: 16px; background: var(--surface-raised); border: 1px solid var(--line); padding: 10px 12px; }}
    .skel {{ height: 12px; background: var(--line); opacity: 0.35; margin: 8px 0; }}
    [hidden] {{ display: none !important; }}
  </style>
</head>
<body>
  <main class="{main_class}">
    <h1>{title}</h1>
    {body}
  </main>
  <script>
    const root = document.documentElement;
    function setTheme(next) {{
      root.dataset.theme = next;
      const btn = document.querySelector("[data-theme-toggle]");
      if (btn) btn.setAttribute("aria-label", next === "dark" ? "Switch to light theme" : "Switch to dark theme");
    }}
    document.querySelector("[data-theme-toggle]")?.addEventListener("click", () => {{
      setTheme(root.dataset.theme === "dark" ? "light" : "dark");
    }});
    {script}
  </script>
</body>
</html>
"""

BODIES = {
    "overlay-dialog": (
        """
    <p class="muted">Escape, backdrop click, and the close control all dismiss the dialog and return focus.</p>
    <button class="primary" id="open-dialog" type="button">Rename mapping</button>
    <div class="backdrop" id="backdrop" hidden></div>
    <div class="dialog" id="dialog" role="dialog" aria-modal="true" aria-labelledby="dialog-title" hidden>
      <h2 id="dialog-title">Rename mapping</h2>
      <p>Give this column map a name operators will recognize.</p>
      <button id="close-dialog" type="button" aria-label="Close">Close</button>
    </div>
        """,
        """
    const openBtn = document.getElementById("open-dialog");
    const dialog = document.getElementById("dialog");
    const backdrop = document.getElementById("backdrop");
    const closeBtn = document.getElementById("close-dialog");
    function openDialog() { dialog.hidden = false; backdrop.hidden = false; closeBtn.focus(); }
    function closeDialog() { dialog.hidden = true; backdrop.hidden = true; openBtn.focus(); }
    openBtn.addEventListener("click", openDialog);
    closeBtn.addEventListener("click", closeDialog);
    backdrop.addEventListener("click", closeDialog);
    document.addEventListener("keydown", (event) => { if (event.key === "Escape" && !dialog.hidden) closeDialog(); });
        """,
    ),
    "side-drawer": (
        """
    <p class="muted">The list stays visible. Escape, backdrop, and Close dismiss the drawer.</p>
    <button class="primary" id="open-drawer" type="button">Inspect row 14</button>
    <div class="backdrop" id="backdrop" hidden></div>
    <aside class="drawer" id="drawer" role="dialog" aria-modal="true" aria-labelledby="drawer-title" hidden>
      <h2 id="drawer-title">Row 14</h2>
      <p>Invoice 1842 is waiting on a tax code.</p>
      <button id="close-drawer" type="button" aria-label="Close">Close</button>
    </aside>
        """,
        """
    const openBtn = document.getElementById("open-drawer");
    const drawer = document.getElementById("drawer");
    const backdrop = document.getElementById("backdrop");
    const closeBtn = document.getElementById("close-drawer");
    function openDrawer() { drawer.hidden = false; backdrop.hidden = false; closeBtn.focus(); }
    function closeDrawer() { drawer.hidden = true; backdrop.hidden = true; openBtn.focus(); }
    openBtn.addEventListener("click", openDrawer);
    closeBtn.addEventListener("click", closeDrawer);
    backdrop.addEventListener("click", closeDrawer);
    document.addEventListener("keydown", (event) => { if (event.key === "Escape" && !drawer.hidden) closeDrawer(); });
        """,
    ),
    "toast-feedback": (
        """
    <p class="muted">A completed save confirms in a toast. A failed save names the reason.</p>
    <button class="primary" id="save-ok" type="button">Save mapping</button>
    <button id="save-fail" type="button">Save locked file</button>
    <div class="toast" id="toast" role="status" hidden></div>
        """,
        """
    const toast = document.getElementById("toast");
    function show(message, ok) {
      toast.hidden = false;
      toast.textContent = message;
      toast.className = "toast " + (ok ? "ok" : "error");
    }
    document.getElementById("save-ok").addEventListener("click", () => show("Saved 12 column mappings.", true));
    document.getElementById("save-fail").addEventListener("click", () => show("Save failed because the file is locked. Retry.", false));
        """,
    ),
    "inline-validation": (
        """
    <form id="amount-form">
      <label for="amount">Amount</label>
      <input id="amount" name="amount" inputmode="decimal" aria-describedby="amount-error">
      <p class="error" id="amount-error" hidden>Amount must be a number.</p>
      <button class="primary" type="submit">Apply</button>
    </form>
        """,
        """
    const input = document.getElementById("amount");
    const error = document.getElementById("amount-error");
    function validate() {
      const ok = input.value.trim() !== "" && !Number.isNaN(Number(input.value));
      error.hidden = ok;
      input.setAttribute("aria-invalid", ok ? "false" : "true");
      return ok;
    }
    input.addEventListener("blur", validate);
    document.getElementById("amount-form").addEventListener("submit", (event) => {
      event.preventDefault();
      validate();
    });
        """,
    ),
    "empty-state": (
        """
    <section id="empty">
      <h2>No conversions yet</h2>
      <p class="muted">Drop a CSV to start. Sample files stay on this machine.</p>
      <button class="primary" type="button">Choose a CSV</button>
    </section>
        """,
        "",
    ),
    "download-export": (
        """
    <p class="muted">Export shows loading, success, and a named failure with retry.</p>
    <button class="primary" id="export-ok" type="button">Export CSV</button>
    <button id="export-fail" type="button">Export locked file</button>
    <p id="export-status" role="status"></p>
        """,
        """
    const status = document.getElementById("export-status");
    function run(ok) {
      status.textContent = "Preparing 128 rows…";
      setTimeout(() => {
        status.textContent = ok ? "Downloaded conversions-2026-12-23.csv." : "Export failed because the file is locked. Retry.";
        status.className = ok ? "ok" : "error";
      }, 400);
    }
    document.getElementById("export-ok").addEventListener("click", () => run(true));
    document.getElementById("export-fail").addEventListener("click", () => run(false));
        """,
    ),
    "icon-theme-toggle": (
        """
    <p class="muted">Theme switching is a sun/moon icon with an accessible name, never a text button.</p>
    <button class="icon-btn" data-theme-toggle type="button" aria-label="Switch to dark theme">
      <svg width="18" height="18" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="3" fill="currentColor"/><path d="M8 1v2M8 13v2M1 8h2M13 8h2M3 3l1.5 1.5M11.5 11.5L13 13M13 3l-1.5 1.5M4.5 11.5L3 13" stroke="currentColor"/></svg>
    </button>
        """,
        "",
    ),
    "skeleton-loading": (
        """
    <button class="primary" id="load" type="button">Load rows</button>
    <div id="skeleton" hidden>
      <div class="skel"></div><div class="skel"></div><div class="skel"></div>
      <p class="muted">Checking 128 rows…</p>
    </div>
    <ul id="rows" hidden><li>Invoice 1842 · waiting on tax code</li><li>Invoice 1843 · ready</li></ul>
        """,
        """
    document.getElementById("load").addEventListener("click", () => {
      document.getElementById("skeleton").hidden = false;
      document.getElementById("rows").hidden = true;
      setTimeout(() => {
        document.getElementById("skeleton").hidden = true;
        document.getElementById("rows").hidden = false;
      }, 500);
    });
        """,
    ),
    "error-retry": (
        """
    <p class="error" id="fail">Could not load invoices. The intranet share is offline.</p>
    <button class="primary" id="retry" type="button">Retry</button>
    <p class="ok" id="ok" hidden>Loaded 2 invoices.</p>
        """,
        """
    document.getElementById("retry").addEventListener("click", () => {
      document.getElementById("fail").hidden = true;
      document.getElementById("ok").hidden = false;
    });
        """,
    ),
    "side-by-side-evidence": (
        """
    <p class="muted">Wide screens keep raw source beside parsed output. Text columns stay capped.</p>
    <div class="split-grid" data-layout="split" data-wide-evidence>
      <section>
        <h2>Raw source</h2>
        <pre>ACCT  0001842  2026-12-23</pre>
      </section>
      <section>
        <h2>Parsed output</h2>
        <p>Account 1842, dated 23 Dec 2026. A person still has to confirm the tax code.</p>
      </section>
    </div>
        """,
        "",
    ),
    "settings-theme": (
        """
    <p class="muted">On a marketing surface the theme control lives in settings, not as a header text button.</p>
    <label for="theme">Appearance</label>
    <select id="theme">
      <option value="light">Light</option>
      <option value="dark">Dark</option>
    </select>
        """,
        """
    document.getElementById("theme").addEventListener("change", (event) => setTheme(event.target.value));
        """,
    ),
}

TSX = {
    "overlay-dialog": """export function OverlayDialog() {
  return (
    <dialog aria-labelledby="dialog-title">
      <h2 id="dialog-title">Rename mapping</h2>
      <button type="button" aria-label="Close">Close</button>
    </dialog>
  );
}
""",
    "icon-theme-toggle": """export function IconThemeToggle({ theme, onToggle }: { theme: "light" | "dark"; onToggle: () => void }) {
  return (
    <button type="button" aria-label={theme === "dark" ? "Switch to light theme" : "Switch to dark theme"} onClick={onToggle}>
      <span aria-hidden="true">{theme === "dark" ? "sun" : "moon"}</span>
    </button>
  );
}
""",
}


def main() -> None:
    index = []
    for recipe in RECIPES:
        dest = ROOT / "recipes" / recipe["slug"]
        dest.mkdir(parents=True, exist_ok=True)
        if recipe.get("handcrafted"):
            index.append({
                "id": recipe["slug"],
                "title": recipe["title"],
                "path": f"recipes/{recipe['slug']}/",
                "level": recipe.get("level", "L1"),
            })
            print(f"kept {dest}")
            continue
        body, script = BODIES[recipe["slug"]]
        (dest / "index.html").write_text(
            SHELL.format(
                title=recipe["title"],
                body=body,
                script=script,
                main_class="split" if recipe["slug"] == "side-by-side-evidence" else "",
            ),
            encoding="utf-8",
        )
        record = {
            "id": recipe["slug"],
            "title": recipe["title"],
            "offline": True,
            "entry": "index.html",
            "level": recipe.get("level", "L1"),
            "invariants": recipe["invariants"],
            "states": recipe["states"],
            "demoStates": ["ready", "loading", "empty", "error"],
            "prefersReducedMotion": True,
            "cssVars": ["--ix-accent", "--ix-bg", "--ix-fg", "--ix-muted", "--ix-danger", "--ix-ok", "--ix-radius", "--ix-space", "--ix-duration", "--ix-ease"],
        }
        if recipe["slug"] in TSX:
            (dest / "component.tsx").write_text(TSX[recipe["slug"]], encoding="utf-8")
            record["component"] = "component.tsx"
        (dest / "recipe.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        index.append({
            "id": recipe["slug"],
            "title": recipe["title"],
            "path": f"recipes/{recipe['slug']}/",
            "level": recipe.get("level", "L1"),
        })
        print(f"wrote {dest}")
    (ROOT / "recipes" / "index.json").write_text(json.dumps({"recipes": index}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
