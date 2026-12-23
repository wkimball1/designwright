#!/usr/bin/env python3
"""Save a validated custom theme into kits/ for reuse.

Usage:
  python tools/validate_theme.py path/to/theme.json
  python tools/save_theme.py path/to/theme.json --id my-domain-theme
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

from validate_theme import check_path

ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _css_from_theme(theme: dict) -> str:
    lines = ["/* Generated from a validated Designwright theme. Do not ship unvalidated tokens. */"]
    for mode, selector in (("light", ':root, [data-theme="light"]'), ("dark", '[data-theme="dark"]')):
        palette = theme["color"][mode]
        lines.append(f"{selector} {{")
        for role, value in palette.items():
            lines.append(f"  --{role}: {value};")
        lines.append("}")
    roles = theme.get("type", {}).get("roles", {})
    lines.append(":root {")
    for role, spec in roles.items():
        stack = spec.get("stack") if isinstance(spec, dict) else spec
        lines.append(f"  --font-{role}: {stack};")
    for index, step in enumerate(theme.get("spacing", {}).get("scale", []), start=1):
        lines.append(f"  --space-{index}: {step}px;")
    radius = theme.get("radius", {})
    for key in ("control", "card", "pill"):
        if key in radius:
            lines.append(f"  --radius-{key}: {radius[key]}px;")
    lines.append("}")
    return "\n".join(lines) + "\n"


def save_theme(source: Path, theme_id: str, kits_root: Path) -> Path:
    if not ID_PATTERN.fullmatch(theme_id):
        raise ValueError("theme id must be lowercase letters, digits, and single hyphens")
    errors = check_path(source)
    if errors:
        raise ValueError("theme failed validation:\n" + "\n".join(errors))
    theme_file = source / "kit.json" if source.is_dir() else source
    theme = json.loads(theme_file.read_text(encoding="utf-8"))
    theme["id"] = theme_id
    theme["themeMode"] = theme.get("themeMode") or "creative-theme"
    dest = kits_root / theme_id
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "kit.json").write_text(json.dumps(theme, indent=2) + "\n", encoding="utf-8")
    (dest / "tokens.css").write_text(_css_from_theme(theme), encoding="utf-8")
    return dest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Save a validated theme into kits/")
    parser.add_argument("path", help="theme.json or kit directory")
    parser.add_argument("--id", required=True, help="kit folder name")
    parser.add_argument("--kits-root", default=None, help="override kits directory")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    kits_root = Path(args.kits_root) if args.kits_root else root / "kits"
    try:
        dest = save_theme(Path(args.path), args.id, kits_root)
    except ValueError as exc:
        print(f"ERROR: {exc}")
        return 1
    print(f"OK: saved validated theme to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
