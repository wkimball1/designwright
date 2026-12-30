#!/usr/bin/env python3
"""Validate the Designwright contract templates, governance docs, catalog, and v0.5 additions.

Skill frontmatter (including unquoted colons) is validated as YAML by
validate_portable_plugin.py, so it is not re-checked here.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from validate_theme import check_path as check_theme_path

REQUIRED_FILES = [
    "templates/STACK.md",
    "templates/DESIGN.md",
    "templates/UX_SPEC.md",
    "docs/taste-ledger.md",
    "docs/maintenance-and-growth-plan.md",
    "rules/invariants.md",
    "patterns/patterns.json",
    "recipes/index.json",
    "recipes/README.md",
    "recipes/microcopy.md",
    "recipes/preview.html",
    "rubrics/ux-rubric.md",
    "kits/README.md",
    "tools/validate_theme.py",
    "tools/save_theme.py",
    "tools/resolve_catalog_source.py",
    "skills/designwright-verify-visual/scripts/page-checks.js",
    "skills/designwright-verify-visual/references/optional-tests.md",
    "catalog/README.md",
    "catalog/catalog.json",
    "catalog/local-checkouts.example.json",
]
REQUIRED_PROFILES = [
    "profiles/marketing-site.json",
    "profiles/internal-b2b-tool.json",
    "profiles/consumer-mobile-app.json",
    "profiles/operational-workbench.json",
]
REQUIRED_KITS = [
    "crisp-utility",
    "dark-technical",
    "warm-editorial",
    "bold-marketing",
    "playful-consumer",
    "signal-workbench",
]
REQUIRED_RECIPES = [
    "overlay-dialog",
    "side-drawer",
    "toast-feedback",
    "inline-validation",
    "empty-state",
    "download-export",
    "icon-theme-toggle",
    "skeleton-loading",
    "error-retry",
    "settings-theme",
    "side-by-side-evidence",
    "bulk-action-bar",
    "undo-snackbar",
    "command-palette",
    "mobile-bottom-sheet",
    "onboarding-checklist",
    "filter-chips-recovery",
    "destructive-confirm",
    "inline-edit-autosave",
    "data-table-workbench",
    "record-file-compare",
    "code-diff-viewer",
]
STACK_STATUSES = {"Allowed", "Conditional", "Blocked"}
UX_REQUIRED_STATES = ["Empty", "Loading", "Warning", "Error", "Undo"]
URL_PATTERN = re.compile(r"https?://", re.IGNORECASE)
PLACEHOLDER_PATTERN = re.compile(r"^`?<[^>]+>`?$")
INVARIANT_MARKERS = [
    "Overlay dismissal",
    "Focus return",
    "Theme toggle",
    "Action feedback",
    "WCAG AA contrast",
    "Keyboard navigation",
    "No horizontal overflow",
    "Visual hierarchy",
    "Anti-AI-slop",
    "Named controls",
    "No pre-selected decision",
    "Enter does not approve",
    "Raw evidence stays visible",
    "Key-caps on buttons",
    "One signal color",
]
DESIGN_HEADER = [
    "Profile:",
    "Theme Mode & Kit/Custom Name:",
    "Core Tokens:",
    "Active Patterns:",
    "Invariants Status:",
]


def _table_rows(lines: list[str]) -> list[list[str]]:
    rows = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            rows.append([cell.strip() for cell in stripped.strip("|").split("|")])
    return rows


def _section(text: str, heading_prefix: str) -> list[str] | None:
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith(heading_prefix)), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return lines[start + 1 : end]


def _check_stack(text: str, errors: list[str]) -> None:
    eligibility = _section(text, "## 1. Environment & Compliance Eligibility")
    if eligibility is None:
        errors.append("templates/STACK.md is missing section: ## 1. Environment & Compliance Eligibility")
    else:
        rows = _table_rows(eligibility)
        if len(rows) < 3:
            errors.append("templates/STACK.md eligibility table has no runtime rows")
        else:
            header, data = rows[0], rows[2:]
            status_col = next((i for i, cell in enumerate(header) if cell.startswith("Status")), None)
            if status_col is None:
                errors.append("templates/STACK.md eligibility table has no Status column")
            else:
                for row in data:
                    value = row[status_col].strip("`") if status_col < len(row) else ""
                    if value not in STACK_STATUSES and not PLACEHOLDER_PATTERN.match(row[status_col] if status_col < len(row) else ""):
                        errors.append(
                            f"templates/STACK.md row {row[0]!r} has status {value!r}; "
                            "use Allowed, Conditional, Blocked, or a <placeholder>"
                        )
    decision = _section(text, "## 4. Decision Log")
    if decision is None:
        errors.append("templates/STACK.md is missing section: ## 4. Decision Log")
    else:
        body = "\n".join(decision)
        for label in ("**Chosen:**", "**Rejected:**"):
            if label not in body:
                errors.append(f"templates/STACK.md Decision Log is missing {label}")


def _check_design(text: str, errors: list[str]) -> None:
    if URL_PATTERN.search(text):
        errors.append("templates/DESIGN.md contains a URL; reference sources belong in the decision record")
    if "Blind origin check" not in text:
        errors.append("templates/DESIGN.md is missing the blind origin check line")
    for role in ("`display`", "`body`", "`data`"):
        if role not in text:
            errors.append(f"templates/DESIGN.md is missing type role {role}")
    header = "\n".join(text.splitlines()[:8])
    for label in DESIGN_HEADER:
        if label not in header:
            errors.append(f"templates/DESIGN.md is missing summary header line: {label}")


def _check_ux(text: str, errors: list[str]) -> None:
    for label in ("Critical Path", "Required States"):
        if label not in text:
            errors.append(f"templates/UX_SPEC.md is missing {label}")
    for state in UX_REQUIRED_STATES:
        if not re.search(rf"^\s*-\s+{state}\b", text, re.MULTILINE):
            errors.append(f"templates/UX_SPEC.md is missing required state: {state}")


def _check_ledger(text: str, errors: list[str]) -> None:
    rows = _table_rows(text.splitlines())
    expected = ["Date", "Project / Surface", "What Failed (UX / Visual / Runtime)", "Rule Added"]
    if not rows or rows[0] != expected:
        errors.append("docs/taste-ledger.md table header must be: " + " | ".join(expected))


def _check_invariants(text: str, errors: list[str]) -> None:
    numbered = re.findall(r"^\d+\.\s+\*\*", text, re.MULTILINE)
    if len(numbered) != 15:
        errors.append(f"rules/invariants.md must list 10 universal invariants plus 5 operational-workbench invariants; found {len(numbered)}")
    for marker in INVARIANT_MARKERS:
        if marker not in text:
            errors.append(f"rules/invariants.md is missing invariant: {marker}")


def _check_profiles(root: Path, errors: list[str]) -> None:
    kits = set(REQUIRED_KITS)
    for rel in REQUIRED_PROFILES:
        path = root / rel
        if not path.is_file():
            errors.append(f"Missing required file: {rel}")
            continue
        try:
            profile = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel} is not valid JSON: {exc}")
            continue
        for key in ("id", "layoutDensity", "motionBudget", "typography", "defaultBaseKit", "themeToggle", "wideDesktop"):
            if key not in profile:
                errors.append(f"{rel} is missing {key}")
        wide = profile.get("wideDesktop") or {}
        if wide.get("viewport") != "2560x1440":
            errors.append(f"{rel} wideDesktop.viewport must be 2560x1440")
        if "contentMaxWidth" not in wide or "proseMaxCh" not in wide:
            errors.append(f"{rel} wideDesktop must set contentMaxWidth and proseMaxCh")
        if profile.get("defaultBaseKit") not in kits:
            errors.append(f"{rel} defaultBaseKit must be one of the six base kits")
        if profile.get("themeToggle") not in {"icon", "settings"}:
            errors.append(f"{rel} themeToggle must be icon or settings")


def _check_kits(root: Path, errors: list[str]) -> None:
    for kit_id in REQUIRED_KITS:
        kit_json = root / "kits" / kit_id / "kit.json"
        kit_css = root / "kits" / kit_id / "tokens.css"
        if not kit_json.is_file():
            errors.append(f"Missing required file: kits/{kit_id}/kit.json")
            continue
        if not kit_css.is_file():
            errors.append(f"Missing required file: kits/{kit_id}/tokens.css")
        errors.extend(check_theme_path(kit_json))
        try:
            kit = json.loads(kit_json.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"kits/{kit_id}/kit.json is not valid JSON: {exc}")
            continue
        if kit.get("id") != kit_id:
            errors.append(f"kits/{kit_id}/kit.json id must be {kit_id}")
        for key in ("type", "spacing", "radius", "components", "states", "carbon_index_tokens", "description", "when_to_use", "avoid_when"):
            if key not in kit:
                errors.append(f"kits/{kit_id}/kit.json is missing {key}")


def _check_patterns(root: Path, errors: list[str]) -> None:
    path = root / "patterns" / "patterns.json"
    if not path.is_file():
        return
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"patterns/patterns.json is not valid JSON: {exc}")
        return
    patterns = payload.get("patterns")
    if not isinstance(patterns, list) or len(patterns) < 12:
        errors.append("patterns/patterns.json must contain at least 12 patterns")
        return
    seen = set()
    for pattern in patterns:
        if not isinstance(pattern, dict):
            errors.append("patterns/patterns.json entries must be objects")
            continue
        for key in ("id", "name", "when_to_use", "avoid_when"):
            if not str(pattern.get(key) or "").strip():
                errors.append(f"pattern {pattern.get('id')!r} is missing {key}")
        pattern_id = pattern.get("id")
        if pattern_id in seen:
            errors.append(f"duplicate pattern id: {pattern_id}")
        seen.add(pattern_id)


def _check_recipes(root: Path, errors: list[str]) -> None:
    index_path = root / "recipes" / "index.json"
    if index_path.is_file():
        try:
            index = json.loads(index_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"recipes/index.json is not valid JSON: {exc}")
            index = {}
        listed = {item.get("id") for item in index.get("recipes", []) if isinstance(item, dict)}
        for slug in REQUIRED_RECIPES:
            if slug not in listed:
                errors.append(f"recipes/index.json is missing {slug}")
    for slug in REQUIRED_RECIPES:
        recipe_json = root / "recipes" / slug / "recipe.json"
        recipe_html = root / "recipes" / slug / "index.html"
        if not recipe_json.is_file():
            errors.append(f"Missing required file: recipes/{slug}/recipe.json")
        else:
            try:
                recipe = json.loads(recipe_json.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"recipes/{slug}/recipe.json is not valid JSON: {exc}")
                recipe = {}
            if recipe.get("level") not in {"L1", "L2"}:
                errors.append(f"recipes/{slug}/recipe.json level must be L1 or L2")
            demo_states = recipe.get("demoStates") or []
            for state in ("ready", "loading", "empty", "error"):
                if state not in demo_states:
                    errors.append(f"recipes/{slug}/recipe.json demoStates is missing {state}")
            if recipe.get("prefersReducedMotion") is not True:
                errors.append(f"recipes/{slug}/recipe.json must set prefersReducedMotion true")
            for key in ("description", "when_to_use", "avoid_when"):
                if not str(recipe.get(key) or "").strip():
                    errors.append(f"recipes/{slug}/recipe.json is missing {key}")
        if not recipe_html.is_file():
            errors.append(f"Missing required file: recipes/{slug}/index.html")
        else:
            html = recipe_html.read_text(encoding="utf-8")
            if "https://" in html:
                errors.append(f"recipes/{slug}/index.html must stay offline and contain no remote URL")
            if "--ix-accent" not in html or "prefers-reduced-motion" not in html:
                errors.append(f"recipes/{slug}/index.html must use --ix-* tokens and a prefers-reduced-motion branch")
    preview = root / "recipes" / "preview.html"
    if preview.is_file():
        html = preview.read_text(encoding="utf-8")
        if "https://" in html:
            errors.append("recipes/preview.html must stay offline and contain no remote URL")
        if "--ix-accent" not in html or "prefers-reduced-motion" not in html:
            errors.append("recipes/preview.html must use --ix-* tokens and a prefers-reduced-motion branch")
        if "data-theme-toggle" not in html:
            errors.append("recipes/preview.html must include an icon theme toggle")
        for slug in REQUIRED_RECIPES:
            if slug not in html:
                errors.append(f"recipes/preview.html is missing recipe {slug}")


def _check_rubric(text: str, errors: list[str]) -> None:
    for marker in ("Job clarity", "State coverage", "Anti-slop", "Theme & contrast"):
        if marker not in text:
            errors.append(f"rubrics/ux-rubric.md is missing dimension: {marker}")


CATALOG_APP_KEYS = (
    "id",
    "name",
    "category",
    "what_it_does",
    "resembles",
    "completeness",
    "license",
    "reuse",
    "patterns",
    "source",
    "upstream_path",
    "links",
)
CATALOG_LICENSES = {"MIT", "Apache-2.0", "AGPL-3.0-only"}
CATALOG_REUSE = {"reuse-with-attribution", "inspiration-only", "no-implementation"}
EVERYTHING_COMMIT = "29453aee8ca22aa6128d7eb7a5e91353de000631"
BUILDER_COMMIT = "4e5f15419d2811ea9544e5db8c1125bce5d1b0b4"


def _check_catalog(root: Path, errors: list[str]) -> None:
    catalog_dir = root / "catalog"
    if catalog_dir.is_dir():
        vendored = [
            path.relative_to(root).as_posix()
            for path in catalog_dir.rglob("*")
            if path.is_file() and path.suffix.lower() in {".js", ".ts", ".tsx", ".jsx", ".mjs", ".css", ".wasm"}
        ]
        if vendored:
            errors.append("catalog/ must not vendor app source: " + ", ".join(vendored))
    path = root / "catalog" / "catalog.json"
    if not path.is_file():
        return
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"catalog/catalog.json is not valid JSON: {exc}")
        return
    sources = payload.get("sources") or {}
    everything = sources.get("everything") or {}
    builder = sources.get("builder") or {}
    if everything.get("commit") != EVERYTHING_COMMIT:
        errors.append("catalog/catalog.json everything commit pin is missing or changed")
    if builder.get("commit") != BUILDER_COMMIT:
        errors.append("catalog/catalog.json builder commit pin is missing or changed")
    if everything.get("checkout_env") != "DESIGNWRIGHT_EVERYTHING_CHECKOUT":
        errors.append("catalog/catalog.json must document DESIGNWRIGHT_EVERYTHING_CHECKOUT")
    if builder.get("checkout_env") != "DESIGNWRIGHT_BUILDER_CHECKOUT":
        errors.append("catalog/catalog.json must document DESIGNWRIGHT_BUILDER_CHECKOUT")
    apps = payload.get("apps")
    if not isinstance(apps, list) or len(apps) != 52:
        errors.append("catalog/catalog.json must contain exactly 52 apps")
        return
    seen: set[str] = set()
    readme = ""
    readme_path = root / "catalog" / "README.md"
    if readme_path.is_file():
        readme = readme_path.read_text(encoding="utf-8")
        for marker in (
            "MIT",
            "Apache-2.0",
            "AGPL-3.0-only",
            "inspiration only",
            "Third-party assets",
            "DESIGNWRIGHT_EVERYTHING_CHECKOUT",
            "DESIGNWRIGHT_BUILDER_CHECKOUT",
            "catalog/local-checkouts.json",
        ):
            if marker not in readme:
                errors.append(f"catalog/README.md is missing {marker}")
    for app in apps:
        if not isinstance(app, dict):
            errors.append("catalog/catalog.json entries must be objects")
            continue
        app_id = str(app.get("id") or "")
        for key in CATALOG_APP_KEYS:
            if key not in app or app.get(key) in (None, "", []):
                errors.append(f"catalog app {app_id!r} is missing {key}")
        if app_id in seen:
            errors.append(f"duplicate catalog app id: {app_id}")
        seen.add(app_id)
        license_name = app.get("license")
        if license_name not in CATALOG_LICENSES:
            errors.append(f"catalog app {app_id!r} has unsupported license {license_name!r}")
        reuse = app.get("reuse")
        if reuse not in CATALOG_REUSE:
            errors.append(f"catalog app {app_id!r} has unsupported reuse {reuse!r}")
        if license_name == "AGPL-3.0-only" and reuse != "inspiration-only":
            errors.append(f"catalog app {app_id!r} is AGPL-3.0-only and must be inspiration-only")
        if license_name in {"MIT", "Apache-2.0"} and app.get("completeness") != "Placeholder only" and reuse != "reuse-with-attribution":
            errors.append(f"catalog app {app_id!r} must allow reuse-with-attribution")
        links = app.get("links") or {}
        pinned = str(links.get("folder_pinned") or "")
        current = str(links.get("folder_current") or "")
        if EVERYTHING_COMMIT not in pinned and BUILDER_COMMIT not in pinned:
            errors.append(f"catalog app {app_id!r} pinned link must include a recorded commit")
        if "github.com/HeyPuter/" not in pinned or "github.com/HeyPuter/" not in current:
            errors.append(f"catalog app {app_id!r} must link the public upstream repository")
        upstream_path = str(app.get("upstream_path") or "")
        if upstream_path.startswith("source/") or upstream_path.startswith("external/"):
            errors.append(f"catalog app {app_id!r} upstream_path must use the real upstream path")
        if app.get("source") == "everything" and not upstream_path.startswith("src/"):
            errors.append(f"catalog app {app_id!r} everything path must start with src/")
        if readme and app_id and f"`{app_id}`" not in readme:
            errors.append(f"catalog/README.md is missing app {app_id}")
    example = root / "catalog" / "local-checkouts.example.json"
    if example.is_file():
        try:
            example_payload = json.loads(example.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"catalog/local-checkouts.example.json is not valid JSON: {exc}")
        else:
            if set(example_payload) != {"everything", "builder"}:
                errors.append("catalog/local-checkouts.example.json must contain everything and builder paths")


def _check_page_checks(text: str, errors: list[str]) -> None:
    if "window.designwrightPageChecks" not in text:
        errors.append("page-checks.js must export window.designwrightPageChecks")
    if "low contrast" not in text:
        errors.append("page-checks.js must check low contrast")
    if "prose wider than 90ch" not in text:
        errors.append("page-checks.js must flag unrestrained prose wider than 90ch on wide desktop")
    if "W >= 2000" not in text:
        errors.append("page-checks.js must check wide desktop viewports such as 2560x1440")


def check(root: Path) -> list[str]:
    errors: list[str] = []
    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            errors.append(f"Missing required file: {rel}")
    checks = {
        "templates/STACK.md": _check_stack,
        "templates/DESIGN.md": _check_design,
        "templates/UX_SPEC.md": _check_ux,
        "docs/taste-ledger.md": _check_ledger,
        "rules/invariants.md": _check_invariants,
        "rubrics/ux-rubric.md": _check_rubric,
        "skills/designwright-verify-visual/scripts/page-checks.js": _check_page_checks,
    }
    for rel, func in checks.items():
        path = root / rel
        if path.is_file():
            func(path.read_text(encoding="utf-8"), errors)
    _check_profiles(root, errors)
    _check_kits(root, errors)
    _check_patterns(root, errors)
    _check_recipes(root, errors)
    _check_catalog(root, errors)
    return errors


def main(repo_root: str | None = None) -> int:
    root = Path(repo_root) if repo_root else Path(__file__).resolve().parents[1]
    tools_dir = Path(__file__).resolve().parent
    if str(tools_dir) not in sys.path:
        sys.path.insert(0, str(tools_dir))
    errors = check(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("OK: v0.3 template, governance, catalog, and v0.5 addition checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
