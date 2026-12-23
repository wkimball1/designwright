#!/usr/bin/env python3
"""Write the five base kits. Run from the repo root when regenerating kits."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

KITS = {
    "crisp-utility": {
        "id": "crisp-utility",
        "name": "Crisp Utility",
        "summary": "Dense work tools, dashboards, and data converters. Cool gray surfaces, compact type, quiet chrome.",
        "themeMode": "base-kit",
        "profileFit": ["internal-b2b-tool"],
        "themeToggle": "icon",
        "surfaceFamily": "cool-neutral",
        "color": {
            "light": {
                "surface": "#f3f5f7",
                "surface-raised": "#ffffff",
                "surface-sunken": "#e6ebf0",
                "line": "#7d8b9a",
                "ink": "#12161c",
                "ink-secondary": "#3a4554",
                "ink-tertiary": "#546070",
                "accent": "#0b57d0",
                "accent-ink": "#ffffff",
                "success": "#0b6b38",
                "warning": "#8a4b00",
                "danger": "#b42318",
                "info": "#0b4f8a",
            },
            "dark": {
                "surface": "#10151c",
                "surface-raised": "#1a212b",
                "surface-sunken": "#0b0e13",
                "line": "#6b7c90",
                "ink": "#e8eef6",
                "ink-secondary": "#b7c2d0",
                "ink-tertiary": "#93a0b0",
                "accent": "#7eb0ff",
                "accent-ink": "#071018",
                "success": "#5dcea0",
                "warning": "#f0c14d",
                "danger": "#ff8a80",
                "info": "#7ec8ff",
            },
        },
        "type": {
            "roles": {
                "display": {"stack": "system-ui, -apple-system, 'Segoe UI', sans-serif", "weight": 650},
                "body": {"stack": "system-ui, -apple-system, 'Segoe UI', sans-serif", "weight": 450},
                "data": {"stack": "ui-monospace, 'SF Mono', Menlo, Consolas, monospace", "weight": 500},
            },
            "scale": [12, 13, 14, 16, 20, 28],
        },
        "spacing": {"density": "dense", "scale": [4, 8, 12, 16, 24, 32, 40]},
        "radius": {"control": 4, "card": 6, "pill": 999},
        "motion": {"durationMs": [80, 120, 160], "easing": "ease-out"},
        "components": {
            "button": {"height": 32, "paddingX": 10},
            "input": {"height": 32},
            "tableRow": {"height": 32},
        },
        "states": {
            "loading": "skeleton rows matching the table",
            "empty": "reason plus the next operator action",
            "error": "named failure, preserved filters, retry",
            "success": "inline confirmation on the changed row",
        },
    },
    "dark-technical": {
        "id": "dark-technical",
        "name": "Dark Technical",
        "summary": "Dev, SEO, and analytics consoles. Dark-first surfaces with a designed light theme, cyan accent, mono figures.",
        "themeMode": "base-kit",
        "profileFit": ["internal-b2b-tool"],
        "themeToggle": "icon",
        "surfaceFamily": "ink-console",
        "color": {
            "light": {
                "surface": "#eef2f5",
                "surface-raised": "#f7fafc",
                "surface-sunken": "#e1e7ed",
                "line": "#738394",
                "ink": "#0f1720",
                "ink-secondary": "#334155",
                "ink-tertiary": "#4b5b6b",
                "accent": "#0e7490",
                "accent-ink": "#ffffff",
                "success": "#0f6b3c",
                "warning": "#8a4b00",
                "danger": "#b42318",
                "info": "#0b4f8a",
            },
            "dark": {
                "surface": "#0b1016",
                "surface-raised": "#141c25",
                "surface-sunken": "#070a0e",
                "line": "#5b6d80",
                "ink": "#e6eef6",
                "ink-secondary": "#b4c3d1",
                "ink-tertiary": "#8fa0b0",
                "accent": "#2dd4bf",
                "accent-ink": "#04211c",
                "success": "#4ade80",
                "warning": "#fbbf24",
                "danger": "#fb7185",
                "info": "#38bdf8",
            },
        },
        "type": {
            "roles": {
                "display": {"stack": "system-ui, -apple-system, 'Segoe UI', sans-serif", "weight": 620},
                "body": {"stack": "system-ui, -apple-system, 'Segoe UI', sans-serif", "weight": 450},
                "data": {"stack": "ui-monospace, 'SF Mono', Menlo, Consolas, monospace", "weight": 500},
            },
            "scale": [12, 13, 14, 16, 22, 30],
        },
        "spacing": {"density": "dense", "scale": [4, 8, 12, 16, 24, 32, 48]},
        "radius": {"control": 4, "card": 8, "pill": 999},
        "motion": {"durationMs": [70, 110, 150], "easing": "ease-out"},
        "components": {
            "button": {"height": 32, "paddingX": 10},
            "input": {"height": 32},
            "tableRow": {"height": 30},
        },
        "states": {
            "loading": "pulse on the metric that is refreshing",
            "empty": "no series yet, with the query that would fill it",
            "error": "collector or query failure with retry",
            "success": "saved query confirmation in the toolbar",
        },
    },
    "warm-editorial": {
        "id": "warm-editorial",
        "name": "Warm Editorial",
        "summary": "Personal and brand apps. Olive-stone surfaces, terracotta accent, humanist sans. Warm without cream paper or serif headlines.",
        "themeMode": "base-kit",
        "profileFit": ["marketing-site", "consumer-mobile-app"],
        "themeToggle": "icon",
        "surfaceFamily": "olive-stone",
        "color": {
            "light": {
                "surface": "#eef1ea",
                "surface-raised": "#f7f8f4",
                "surface-sunken": "#e2e6dc",
                "line": "#7d8874",
                "ink": "#1c2118",
                "ink-secondary": "#3f4a38",
                "ink-tertiary": "#55604d",
                "accent": "#9a3412",
                "accent-ink": "#fff7f2",
                "success": "#3f6212",
                "warning": "#854d0e",
                "danger": "#9f1239",
                "info": "#1e4d6b",
            },
            "dark": {
                "surface": "#161814",
                "surface-raised": "#21241e",
                "surface-sunken": "#10120e",
                "line": "#6d7666",
                "ink": "#eef1e8",
                "ink-secondary": "#c5ccb8",
                "ink-tertiary": "#9aa38e",
                "accent": "#fb923c",
                "accent-ink": "#2a1206",
                "success": "#a3e635",
                "warning": "#fbbf24",
                "danger": "#fb7185",
                "info": "#7dd3fc",
            },
        },
        "type": {
            "roles": {
                "display": {"stack": "system-ui, -apple-system, 'Segoe UI', sans-serif", "weight": 640},
                "body": {"stack": "system-ui, -apple-system, 'Segoe UI', sans-serif", "weight": 450},
                "data": {"stack": "ui-monospace, 'SF Mono', Menlo, Consolas, monospace", "weight": 500},
            },
            "scale": [13, 15, 16, 20, 28, 40],
        },
        "spacing": {"density": "comfortable", "scale": [4, 8, 12, 16, 24, 40, 64]},
        "radius": {"control": 8, "card": 12, "pill": 999},
        "motion": {"durationMs": [120, 180, 240], "easing": "ease-out"},
        "components": {
            "button": {"height": 40, "paddingX": 16},
            "input": {"height": 40},
            "tableRow": {"height": 44},
        },
        "states": {
            "loading": "quiet placeholder blocks in the reading column",
            "empty": "one sentence and a single next step",
            "error": "plain-language failure with retry",
            "success": "short confirmation near the action",
        },
    },
    "bold-marketing": {
        "id": "bold-marketing",
        "name": "Bold Marketing",
        "summary": "Landing pages and product launches. High-contrast ink, burnt-orange accent, large display type, sparse layout.",
        "themeMode": "base-kit",
        "profileFit": ["marketing-site"],
        "themeToggle": "settings",
        "surfaceFamily": "neutral-launch",
        "color": {
            "light": {
                "surface": "#f7f7f5",
                "surface-raised": "#ffffff",
                "surface-sunken": "#ecece8",
                "line": "#8a8a84",
                "ink": "#111110",
                "ink-secondary": "#3a3a36",
                "ink-tertiary": "#555550",
                "accent": "#c2410c",
                "accent-ink": "#ffffff",
                "success": "#166534",
                "warning": "#9a3412",
                "danger": "#b91c1c",
                "info": "#1d4ed8",
            },
            "dark": {
                "surface": "#121211",
                "surface-raised": "#1c1c1a",
                "surface-sunken": "#0b0b0a",
                "line": "#6f6f68",
                "ink": "#f5f5f2",
                "ink-secondary": "#c8c8c0",
                "ink-tertiary": "#9c9c94",
                "accent": "#fb923c",
                "accent-ink": "#2a1206",
                "success": "#4ade80",
                "warning": "#fdba74",
                "danger": "#f87171",
                "info": "#93c5fd",
            },
        },
        "type": {
            "roles": {
                "display": {"stack": "system-ui, -apple-system, 'Segoe UI', sans-serif", "weight": 720},
                "body": {"stack": "system-ui, -apple-system, 'Segoe UI', sans-serif", "weight": 450},
                "data": {"stack": "ui-monospace, 'SF Mono', Menlo, Consolas, monospace", "weight": 500},
            },
            "scale": [14, 16, 18, 24, 40, 64],
        },
        "spacing": {"density": "sparse", "scale": [8, 12, 16, 24, 40, 64, 96]},
        "radius": {"control": 10, "card": 16, "pill": 999},
        "motion": {"durationMs": [140, 200, 280], "easing": "cubic-bezier(0.2, 0.8, 0.2, 1)"},
        "components": {
            "button": {"height": 48, "paddingX": 20},
            "input": {"height": 48},
            "tableRow": {"height": 48},
        },
        "states": {
            "loading": "button busy state with the original label reserved",
            "empty": "not used on a launch page; waitlist empty is a prompt",
            "error": "form error beside the field, never a toast alone",
            "success": "confirmation that names what was submitted",
        },
    },
    "playful-consumer": {
        "id": "playful-consumer",
        "name": "Playful Consumer",
        "summary": "Upbeat mobile-first consumer apps. Teal accent, rounded controls, generous tap targets, bottom navigation.",
        "themeMode": "base-kit",
        "profileFit": ["consumer-mobile-app"],
        "themeToggle": "icon",
        "surfaceFamily": "cool-sky",
        "color": {
            "light": {
                "surface": "#f4f7fb",
                "surface-raised": "#ffffff",
                "surface-sunken": "#e7eef6",
                "line": "#7b8ea3",
                "ink": "#142033",
                "ink-secondary": "#334155",
                "ink-tertiary": "#4b5d73",
                "accent": "#0f766e",
                "accent-ink": "#ffffff",
                "success": "#157a3a",
                "warning": "#9a4d00",
                "danger": "#be123c",
                "info": "#1d4ed8",
            },
            "dark": {
                "surface": "#101826",
                "surface-raised": "#1a2436",
                "surface-sunken": "#0b111b",
                "line": "#64748b",
                "ink": "#eef4ff",
                "ink-secondary": "#c0cde0",
                "ink-tertiary": "#93a4bb",
                "accent": "#2dd4bf",
                "accent-ink": "#04211c",
                "success": "#4ade80",
                "warning": "#fbbf24",
                "danger": "#fb7185",
                "info": "#7dd3fc",
            },
        },
        "type": {
            "roles": {
                "display": {"stack": "system-ui, -apple-system, 'Segoe UI', sans-serif", "weight": 700},
                "body": {"stack": "system-ui, -apple-system, 'Segoe UI', sans-serif", "weight": 450},
                "data": {"stack": "ui-monospace, 'SF Mono', Menlo, Consolas, monospace", "weight": 500},
            },
            "scale": [13, 15, 16, 20, 28, 36],
        },
        "spacing": {"density": "comfortable", "scale": [4, 8, 12, 16, 24, 32, 48]},
        "radius": {"control": 12, "card": 18, "pill": 999},
        "motion": {"durationMs": [120, 180, 260], "easing": "cubic-bezier(0.2, 0.8, 0.2, 1)"},
        "components": {
            "button": {"height": 44, "paddingX": 16},
            "input": {"height": 44},
            "tableRow": {"height": 48},
        },
        "states": {
            "loading": "skeleton cards matching the feed",
            "empty": "friendly reason and one primary action",
            "error": "recoverable message with retry",
            "success": "toast plus the updated item",
        },
    },
}


def css_for(kit: dict) -> str:
    lines = [f"/* {kit['name']} tokens. Light and dark are designed separately. */"]
    for mode, selector in (("light", ':root, [data-theme="light"]'), ("dark", '[data-theme="dark"]')):
        lines.append(f"{selector} {{")
        for role, value in kit["color"][mode].items():
            lines.append(f"  --{role}: {value};")
        lines.append("}")
    lines.append(":root {")
    for role, spec in kit["type"]["roles"].items():
        lines.append(f"  --font-{role}: {spec['stack']};")
        lines.append(f"  --weight-{role}: {spec['weight']};")
    for index, step in enumerate(kit["type"]["scale"], start=1):
        lines.append(f"  --text-{index}: {step}px;")
    for index, step in enumerate(kit["spacing"]["scale"], start=1):
        lines.append(f"  --space-{index}: {step}px;")
    for key, value in kit["radius"].items():
        lines.append(f"  --radius-{key}: {value}px;")
    lines.append("}")
    return "\n".join(lines) + "\n"


def main() -> None:
    for kit_id, kit in KITS.items():
        dest = ROOT / "kits" / kit_id
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "kit.json").write_text(json.dumps(kit, indent=2) + "\n", encoding="utf-8")
        (dest / "tokens.css").write_text(css_for(kit), encoding="utf-8")
        print(f"wrote {dest}")


if __name__ == "__main__":
    main()
