#!/usr/bin/env python3
"""Validate a Designwright kit or AI-generated creative theme.

Checks WCAG AA contrast for required foreground/background pairs, light/dark
surface separation, and anti-slop rules. Run before any UI code is written.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

HEX_PATTERN = re.compile(r"^#(?:[0-9a-fA-F]{6})$")
REQUIRED_COLOR_ROLES = (
    "surface",
    "surface-raised",
    "surface-sunken",
    "line",
    "line-subtle",
    "ink",
    "ink-secondary",
    "ink-tertiary",
    "accent",
    "accent-ink",
    "accent_fill",
    "accent_text",
    "accent_wash",
    "on_accent",
    "success",
    "warning",
    "danger",
    "info",
)
ACCENT_TEXT_SURFACES = ("surface", "surface-raised", "surface-sunken")
CARBON_KEYS = ("accent", "bg", "fg", "muted", "danger", "success", "radius", "space", "duration", "ease")
CARBON_HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
CARBON_PX = re.compile(r"^(?:0|[1-9][0-9]?)px$")
CARBON_MS = re.compile(r"^(?:0|[1-9][0-9]{0,3})ms$")
CARBON_EASE = {"linear", "ease", "ease-in", "ease-out", "ease-in-out"}
SLASHED_ZERO_KITS = {"signal-workbench", "crisp-utility", "dark-technical"}
DATA_FONT_HINTS = ("google sans code", "ibm plex mono", "jetbrains mono")
TEXT_PAIRS = (
    ("ink", "surface"),
    ("ink", "surface-raised"),
    ("ink", "surface-sunken"),
    ("ink-secondary", "surface"),
    ("ink-secondary", "surface-raised"),
    ("ink-secondary", "surface-sunken"),
    ("ink-tertiary", "surface"),
    ("ink-tertiary", "surface-raised"),
    ("accent-ink", "accent"),
    ("success", "surface"),
    ("warning", "surface"),
    ("danger", "surface"),
    ("info", "surface"),
)
UI_PAIRS = (("line", "surface"),)
SERIF_HINTS = ("georgia", "garamond", "palatino", "times", "serif", "playfair", "merriweather", "libre baskerville")
PURPLE_HINTS = ("purple", "violet", "indigo", "#7c3aed", "#8b5cf6", "#6366f1", "#a855f7")
THEME_TOGGLE_OK = {"icon", "settings"}


def _hex_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16)


def _channel(value: int) -> float:
    scaled = value / 255
    return scaled / 12.92 if scaled <= 0.04045 else ((scaled + 0.055) / 1.055) ** 2.4


def relative_luminance(value: str) -> float:
    red, green, blue = _hex_rgb(value)
    return 0.2126 * _channel(red) + 0.7152 * _channel(green) + 0.0722 * _channel(blue)


def contrast_ratio(foreground: str, background: str) -> float:
    lighter = max(relative_luminance(foreground), relative_luminance(background))
    darker = min(relative_luminance(foreground), relative_luminance(background))
    return (lighter + 0.05) / (darker + 0.05)


def _hsv(value: str) -> tuple[float, float, float]:
    red, green, blue = [channel / 255 for channel in _hex_rgb(value)]
    maximum, minimum = max(red, green, blue), min(red, green, blue)
    delta = maximum - minimum
    if delta == 0:
        hue = 0.0
    elif maximum == red:
        hue = (60 * ((green - blue) / delta) + 360) % 360
    elif maximum == green:
        hue = (60 * ((blue - red) / delta) + 120) % 360
    else:
        hue = (60 * ((red - green) / delta) + 240) % 360
    saturation = 0.0 if maximum == 0 else delta / maximum
    return hue, saturation, maximum


def is_cream_or_beige(value: str) -> bool:
    red, green, blue = _hex_rgb(value)
    if min(red, green, blue) < 200:
        return False
    if blue + 8 >= min(red, green):
        return False
    return (max(red, green, blue) - min(red, green, blue)) < 40


def is_purple_saas(value: str) -> bool:
    hue, saturation, brightness = _hsv(value)
    return 250 <= hue <= 290 and saturation >= 0.35 and brightness >= 0.35


def _load_theme(path: Path) -> dict[str, Any]:
    if path.is_dir():
        candidate = path / "kit.json"
        if not candidate.is_file():
            candidate = path / "theme.json"
        path = candidate
    return json.loads(path.read_text(encoding="utf-8"))


def _display_stack(theme: dict[str, Any]) -> str:
    roles = ((theme.get("type") or {}).get("roles") or {})
    display = roles.get("display") or {}
    return str(display.get("stack") or display.get("family") or "").lower()


def _uses_serif(theme: dict[str, Any]) -> bool:
    stack = _display_stack(theme)
    return any(hint in stack for hint in SERIF_HINTS)


def check_theme(theme: dict[str, Any], source: str = "theme") -> list[str]:
    errors: list[str] = []
    color = theme.get("color")
    if not isinstance(color, dict):
        return [f"{source}: missing color object"]

    toggle = str(theme.get("themeToggle") or "").strip().lower()
    if toggle not in THEME_TOGGLE_OK:
        errors.append(f"{source}: themeToggle must be 'icon' or 'settings', not a text button")

    for mode in ("light", "dark"):
        palette = color.get(mode)
        if not isinstance(palette, dict):
            errors.append(f"{source}: missing color.{mode}")
            continue
        for role in REQUIRED_COLOR_ROLES:
            value = palette.get(role)
            if not isinstance(value, str) or not HEX_PATTERN.fullmatch(value):
                errors.append(f"{source}: color.{mode}.{role} must be a #RRGGBB hex")
        if errors:
            continue
        for foreground, background in TEXT_PAIRS:
            ratio = contrast_ratio(palette[foreground], palette[background])
            if ratio < 4.5:
                errors.append(
                    f"{source}: {mode} {foreground} on {background} is {ratio:.2f}:1; WCAG AA needs 4.5:1"
                )
        for foreground, background in UI_PAIRS:
            ratio = contrast_ratio(palette[foreground], palette[background])
            if ratio < 3.0:
                errors.append(
                    f"{source}: {mode} {foreground} on {background} is {ratio:.2f}:1; UI contrast needs 3:1"
                )
        line_ratio = contrast_ratio(palette["line"], palette["surface"])
        subtle_ratio = contrast_ratio(palette["line-subtle"], palette["surface"])
        if subtle_ratio < 1.15 or subtle_ratio >= 2.6:
            errors.append(
                f"{source}: {mode} line-subtle on surface is {subtle_ratio:.2f}:1; hairlines need 1.15:1 to under 2.6:1"
            )
        if subtle_ratio >= line_ratio:
            errors.append(
                f"{source}: {mode} line-subtle on surface is {subtle_ratio:.2f}:1; it must stay softer than line at {line_ratio:.2f}:1"
            )
        for background in ACCENT_TEXT_SURFACES:
            ratio = contrast_ratio(palette["accent_text"], palette[background])
            if ratio < 4.5:
                errors.append(
                    f"{source}: {mode} accent_text on {background} is {ratio:.2f}:1; WCAG AA needs 4.5:1"
                )
        on_accent = contrast_ratio(palette["on_accent"], palette["accent_fill"])
        if on_accent < 4.5:
            errors.append(
                f"{source}: {mode} on_accent on accent_fill is {on_accent:.2f}:1; WCAG AA needs 4.5:1"
            )
        wash_ink = contrast_ratio(palette["ink"], palette["accent_wash"])
        if wash_ink < 4.5:
            errors.append(
                f"{source}: {mode} ink on accent_wash is {wash_ink:.2f}:1; WCAG AA needs 4.5:1"
            )

    light = color.get("light") if isinstance(color.get("light"), dict) else {}
    dark = color.get("dark") if isinstance(color.get("dark"), dict) else {}
    if HEX_PATTERN.fullmatch(str(light.get("surface", ""))) and HEX_PATTERN.fullmatch(str(dark.get("surface", ""))):
        light_l = relative_luminance(light["surface"])
        dark_l = relative_luminance(dark["surface"])
        if light_l < 0.7:
            errors.append(f"{source}: light surface luminance {light_l:.3f} is too dark")
        if dark_l > 0.15:
            errors.append(f"{source}: dark surface luminance {dark_l:.3f} is too light")
        if abs(light_l - dark_l) < 0.5:
            errors.append(f"{source}: light and dark surfaces are not separated enough")
        if is_cream_or_beige(light["surface"]) and _uses_serif(theme):
            errors.append(f"{source}: cream/beige paper surface with a serif headline is banned AI-slop")
        if is_cream_or_beige(light["surface"]) and str(theme.get("surfaceFamily", "")).lower() in {"paper", "parchment", "cream"}:
            errors.append(f"{source}: cream/beige paper surface is banned unless the brief demands it")

    blob = json.dumps(theme).lower()
    if "linear-gradient" in blob and any(hint in blob for hint in PURPLE_HINTS):
        errors.append(f"{source}: purple-to-blue SaaS gradient is banned AI-slop")
    accent_light = str(light.get("accent", ""))
    accent_dark = str(dark.get("accent", ""))
    if HEX_PATTERN.fullmatch(accent_light) and is_purple_saas(accent_light) and "gradient" in blob:
        errors.append(f"{source}: purple accent plus gradient reads as generic SaaS")
    if HEX_PATTERN.fullmatch(accent_dark) and is_purple_saas(accent_dark) and "gradient" in blob:
        errors.append(f"{source}: purple accent plus gradient reads as generic SaaS")

    type_roles = ((theme.get("type") or {}).get("roles") or {})
    for role in ("display", "body", "data"):
        if role not in type_roles:
            errors.append(f"{source}: missing type role {role}")
        else:
            stack = str((type_roles.get(role) or {}).get("stack") or "")
            if "system-ui" == stack.strip() or stack.strip() in {"system-ui, sans-serif", "ui-monospace, monospace"}:
                errors.append(f"{source}: type role {role} needs an intentional open-licensed pairing, not a bare system default")
    data_stack = str((type_roles.get("data") or {}).get("stack") or "").lower()
    kit_id = str(theme.get("id") or "")
    if kit_id in SLASHED_ZERO_KITS or theme.get("requiresSlashedZero"):
        if not any(hint in data_stack for hint in DATA_FONT_HINTS) and not (type_roles.get("data") or {}).get("slashedZero"):
            errors.append(f"{source}: data type must use a slashed-zero monospace so 0 and O cannot be confused")
    carbon = theme.get("carbon_index_tokens")
    if not isinstance(carbon, dict):
        errors.append(f"{source}: missing carbon_index_tokens")
    else:
        for mode in ("light", "dark"):
            block = carbon.get(mode)
            if not isinstance(block, dict):
                errors.append(f"{source}: carbon_index_tokens.{mode} is missing")
                continue
            for key in CARBON_KEYS:
                value = block.get(key)
                if not isinstance(value, str):
                    errors.append(f"{source}: carbon_index_tokens.{mode}.{key} must be a string")
                    continue
                if key in {"accent", "bg", "fg", "muted", "danger", "success"} and not CARBON_HEX.fullmatch(value):
                    errors.append(f"{source}: carbon_index_tokens.{mode}.{key} must be #rrggbb")
                elif key in {"radius", "space"} and not CARBON_PX.fullmatch(value):
                    errors.append(f"{source}: carbon_index_tokens.{mode}.{key} must be 0-99px")
                elif key == "duration" and not CARBON_MS.fullmatch(value):
                    errors.append(f"{source}: carbon_index_tokens.{mode}.{key} must be 0-9999ms")
                elif key == "ease" and value not in CARBON_EASE:
                    errors.append(f"{source}: carbon_index_tokens.{mode}.ease must be a Carbon Index easing keyword")
    spacing = (theme.get("spacing") or {}).get("scale")
    if not isinstance(spacing, list) or len(spacing) < 5:
        errors.append(f"{source}: spacing.scale must list at least five steps")
    radius = theme.get("radius") or {}
    for key in ("control", "card"):
        if key not in radius:
            errors.append(f"{source}: missing radius.{key}")
    return errors


def check_path(path: Path) -> list[str]:
    try:
        theme = _load_theme(path)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return [f"{path}: cannot read theme: {exc}"]
    if not isinstance(theme, dict):
        return [f"{path}: theme must be a JSON object"]
    return check_theme(theme, source=str(path))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a Designwright kit or creative theme")
    parser.add_argument("path", help="kit.json, theme.json, or a kit directory")
    args = parser.parse_args(argv)
    errors = check_path(Path(args.path))
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"OK: {args.path} passed theme validation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
