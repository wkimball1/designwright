#!/usr/bin/env python3
"""Write the six base kits. Run from the repo root when regenerating kits."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

KITS = {
    "crisp-utility": {
        "id": "crisp-utility",
        "name": "Crisp Utility",
        "summary": "Dense work tools, dashboards, and record-conversion screens. Cool gray surfaces, compact type, quiet chrome.",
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
                "line-subtle": "#c7ced5",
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
                "line-subtle": "#2b343f",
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
                "line-subtle": "#c3cbd3",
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
                "line-subtle": "#29323d",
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
                "line-subtle": "#c5cbc0",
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
                "line-subtle": "#33372f",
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
                "line-subtle": "#cfcfcb",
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
                "line-subtle": "#32322f",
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
                "line-subtle": "#c7d0da",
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
                "line-subtle": "#2c3647",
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
    "signal-workbench": {
        "id": "signal-workbench",
        "name": "Signal Workbench",
        "summary": "High-stakes operational workbench. One orange signal means a person is needed. Cool near-greys, dark-first tonal layers, no green-for-done.",
        "themeMode": "base-kit",
        "profileFit": ["operational-workbench"],
        "themeToggle": "icon",
        "surfaceFamily": "cool-near-black",
        "signalRule": "accent means a person is needed here; done is plain words, never green",
        "color": {
            "light": {
                "surface": "#ffffff",
                "surface-raised": "#f2f3f6",
                "surface-sunken": "#e5e7ec",
                "line": "#6c717e",
                "line-subtle": "#d4d6da",
                "ink": "#0c0d10",
                "ink-secondary": "#434751",
                "ink-tertiary": "#5a5f6b",
                "accent": "#f05a14",
                "accent-ink": "#160800",
                "accent_fill": "#f05a14",
                "accent_text": "#b23a00",
                "accent_wash": "#ffeadf",
                "on_accent": "#160800",
                "success": "#5a5f6b",
                "warning": "#b23a00",
                "danger": "#b23a00",
                "info": "#434751",
            },
            "dark": {
                "surface": "#0a0b0e",
                "surface-raised": "#1e2129",
                "surface-sunken": "#14161b",
                "line": "#7e8493",
                "line-subtle": "#2c2e35",
                "ink": "#f3f4f6",
                "ink-secondary": "#bcc1cc",
                "ink-tertiary": "#979dab",
                "accent": "#ff6f33",
                "accent-ink": "#160800",
                "accent_fill": "#ff6f33",
                "accent_text": "#ff8450",
                "accent_wash": "#2b1509",
                "on_accent": "#160800",
                "success": "#979dab",
                "warning": "#ff8450",
                "danger": "#ff8450",
                "info": "#bcc1cc",
            },
        },
        "type": {
            "roles": {
                "display": {"stack": "'Bricolage Grotesque', 'Hanken Grotesk', system-ui, sans-serif", "weight": 700, "license": "OFL-1.1"},
                "body": {"stack": "'Hanken Grotesk', system-ui, sans-serif", "weight": 450, "license": "OFL-1.1"},
                "data": {"stack": "'Google Sans Code', 'IBM Plex Mono', ui-monospace, monospace", "weight": 500, "license": "OFL-1.1", "slashedZero": True},
            },
            "scale": [12, 13, 15, 16, 28, 40],
        },
        "spacing": {"density": "dense", "scale": [6, 8, 10, 12, 14, 24, 40]},
        "radius": {"control": 10, "card": 12, "pill": 999},
        "motion": {"durationMs": [80, 120, 160], "easing": "ease-out"},
        "components": {
            "button": {"height": 44, "paddingX": 14},
            "input": {"height": 44},
            "tableRow": {"height": 36},
        },
        "states": {
            "loading": "plain progress words, no spinner-only wait",
            "empty": "nothing waiting, said in words",
            "error": "named failure with the raw evidence still visible",
            "success": "plain confirmation; done is never green",
        },
    },
}

FONTS = {
    "crisp-utility": {
        "display": {"stack": "'IBM Plex Sans', system-ui, sans-serif", "license": "OFL-1.1"},
        "body": {"stack": "'IBM Plex Sans', system-ui, sans-serif", "license": "OFL-1.1"},
        "data": {"stack": "'IBM Plex Mono', ui-monospace, monospace", "license": "OFL-1.1", "slashedZero": True},
    },
    "dark-technical": {
        "display": {"stack": "'IBM Plex Sans', system-ui, sans-serif", "license": "OFL-1.1"},
        "body": {"stack": "'IBM Plex Sans', system-ui, sans-serif", "license": "OFL-1.1"},
        "data": {"stack": "'JetBrains Mono', 'IBM Plex Mono', ui-monospace, monospace", "license": "OFL-1.1", "slashedZero": True},
    },
    "warm-editorial": {
        "display": {"stack": "'Source Sans 3', system-ui, sans-serif", "license": "OFL-1.1"},
        "body": {"stack": "'Source Sans 3', system-ui, sans-serif", "license": "OFL-1.1"},
        "data": {"stack": "'IBM Plex Mono', ui-monospace, monospace", "license": "OFL-1.1", "slashedZero": True},
    },
    "bold-marketing": {
        "display": {"stack": "Outfit, 'Source Sans 3', system-ui, sans-serif", "license": "OFL-1.1"},
        "body": {"stack": "'Source Sans 3', system-ui, sans-serif", "license": "OFL-1.1"},
        "data": {"stack": "'IBM Plex Mono', ui-monospace, monospace", "license": "OFL-1.1", "slashedZero": True},
    },
    "playful-consumer": {
        "display": {"stack": "'Plus Jakarta Sans', system-ui, sans-serif", "license": "OFL-1.1"},
        "body": {"stack": "'Plus Jakarta Sans', system-ui, sans-serif", "license": "OFL-1.1"},
        "data": {"stack": "'IBM Plex Mono', ui-monospace, monospace", "license": "OFL-1.1", "slashedZero": True},
    },
}

ACCENTS = {
    "crisp-utility": {
        "light": {"accent_fill": "#0b57d0", "accent_text": "#0b57d0", "accent_wash": "#e7f0ff", "on_accent": "#ffffff"},
        "dark": {"accent_fill": "#7eb0ff", "accent_text": "#7eb0ff", "accent_wash": "#152033", "on_accent": "#071018"},
    },
    "dark-technical": {
        "light": {"accent_fill": "#0e7490", "accent_text": "#0b5f75", "accent_wash": "#e6f6f8", "on_accent": "#ffffff"},
        "dark": {"accent_fill": "#2dd4bf", "accent_text": "#2dd4bf", "accent_wash": "#0d2422", "on_accent": "#04211c"},
    },
    "warm-editorial": {
        "light": {"accent_fill": "#9a3412", "accent_text": "#9a3412", "accent_wash": "#f3e6df", "on_accent": "#fff7f2"},
        "dark": {"accent_fill": "#fb923c", "accent_text": "#fb923c", "accent_wash": "#2a1c12", "on_accent": "#2a1206"},
    },
    "bold-marketing": {
        "light": {"accent_fill": "#c2410c", "accent_text": "#9a3412", "accent_wash": "#f8ebe4", "on_accent": "#ffffff"},
        "dark": {"accent_fill": "#fb923c", "accent_text": "#fb923c", "accent_wash": "#2a1c12", "on_accent": "#2a1206"},
    },
    "playful-consumer": {
        "light": {"accent_fill": "#0f766e", "accent_text": "#0f766e", "accent_wash": "#e6f4f2", "on_accent": "#ffffff"},
        "dark": {"accent_fill": "#2dd4bf", "accent_text": "#2dd4bf", "accent_wash": "#0d2422", "on_accent": "#04211c"},
    },
}

EASE_OK = {"linear", "ease", "ease-in", "ease-out", "ease-in-out"}


def _carbon_tokens(kit: dict, mode: str) -> dict:
    palette = kit["color"][mode]
    radius = min(int(kit["radius"]["control"]), 99)
    space = min(int(kit["spacing"]["scale"][2]), 99)
    duration = min(int(kit["motion"]["durationMs"][1]), 9999)
    ease = kit["motion"]["easing"] if kit["motion"]["easing"] in EASE_OK else "ease-out"
    return {
        "accent": palette.get("accent_fill") or palette["accent"],
        "bg": palette["surface"],
        "fg": palette["ink"],
        "muted": palette["ink-secondary"],
        "danger": palette["danger"],
        "success": palette["success"],
        "radius": f"{radius}px",
        "space": f"{space}px",
        "duration": f"{duration}ms",
        "ease": ease,
    }


def enrich(kit: dict) -> dict:
    kit_id = kit["id"]
    if kit_id in FONTS:
        for role, spec in FONTS[kit_id].items():
            kit["type"]["roles"][role].update(spec)
    if kit_id in ACCENTS:
        for mode, tokens in ACCENTS[kit_id].items():
            kit["color"][mode].update(tokens)
            kit["color"][mode]["accent"] = tokens["accent_fill"]
            kit["color"][mode]["accent-ink"] = tokens["on_accent"]
    kit["carbon_index_tokens"] = {
        "light": _carbon_tokens(kit, "light"),
        "dark": _carbon_tokens(kit, "dark"),
    }
    return kit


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
        kit = enrich(kit)
        dest = ROOT / "kits" / kit_id
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "kit.json").write_text(json.dumps(kit, indent=2) + "\n", encoding="utf-8")
        (dest / "tokens.css").write_text(css_for(kit), encoding="utf-8")
        print(f"wrote {dest}")


if __name__ == "__main__":
    main()
