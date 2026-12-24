# Base kits and theme modes

Six starting kits live here. Each kit has `kit.json` (semantic tokens, a 4-part accent set, open-licensed font pairings, and `carbon_index_tokens`) and `tokens.css` (light and dark). `line` stays at 3:1 or stronger against `surface` for inputs, selects, and other interactive control outlines. `line-subtle` is the softer structural hairline for cards, table rows, sidebar edges, and section dividers. Validate any kit or creative theme before UI code is written:

```text
python tools/validate_theme.py kits/crisp-utility
```

## Theme modes

- **Base Kit.** Auto-picked from the app profile. Unbranded new projects do not stall on a 2-3 direction picker.
- **Kit Remix.** Start from a base kit and swap palette, typography, or density. Re-run the validator.
- **Creative Theme.** Synthesize an original, domain-tailored theme. It must pass the same validator.

## Save a custom theme

1. Write `theme.json` with the same shape as a kit (`color.light`, `color.dark` including `line`, `line-subtle`, `accent_fill`, `accent_text`, `accent_wash`, and `on_accent`, type roles, spacing, radius, `themeToggle` of `icon` or `settings`, and `carbon_index_tokens`).
2. Run `python tools/validate_theme.py path/to/theme.json`.
3. If it passes, run `python tools/save_theme.py path/to/theme.json --id my-domain-theme`.
4. The validated copy lands in `kits/my-domain-theme/` for reuse.

Do not save a theme that fails contrast, surface separation, or anti-slop checks.

## Kit labels

Each `kit.json` names the kit, says what it is, when it fits, and when not to use it.

| Kit | Fits | Avoid when |
| :--- | :--- | :--- |
| Crisp Utility | Dense internal tools, dashboards, record-conversion screens | Marketing launches, playful consumer apps, high-stakes orange-signal review |
| Dark Technical | Developer, SEO, and analytics consoles | Consumer onboarding, brand storytelling, Signal Workbench review |
| Warm Editorial | Personal and brand apps that need a calm humanist tone | Dense operator tables or approval workbenches |
| Bold Marketing | Landing pages and product launches | Dashboards, tables, and other operate surfaces |
| Playful Consumer | Mobile-first consumer apps | Dense admin tools or sparse launch pages |
| Signal Workbench | Operational review where a person must judge evidence | Marketing, casual consumer apps, decorative orange |

## Color and border tokens

Every kit defines these roles in light and dark.

| Token | What it is | Use it for | Do not use it for |
| :--- | :--- | :--- | :--- |
| `surface` | Page background | The canvas behind the workspace | Raised cards or sunken wells |
| `surface-raised` | Lifted panel | Cards, dialogs, tables, sheets | The page canvas |
| `surface-sunken` | Recessed well | Input wells, segmented tracks, quiet fills | Primary action fills |
| `line` | Interactive outline, at least 3:1 on `surface` | Inputs, selects, and other focusable control borders | Table rows, cards, sidebar edges, sheet dividers |
| `line-subtle` | Structural hairline, softer than `line` | Cards, table row dividers, sidebar edges, section dividers, sheet rows | Input or select outlines |
| `ink` | Primary text | Body copy and headings | Muted helper text |
| `ink-secondary` | Secondary text | Supporting copy | Primary headings |
| `ink-tertiary` | Tertiary text | Quiet metadata that still meets contrast | Body copy |
| `accent` | Brand or action color | Primary actions and focus | Status rainbows |
| `accent-ink` | Text on `accent` | Labels on accent fills | Page text |
| `accent_fill` | Fill behind `on_accent` | Primary buttons | Hairlines |
| `accent_text` | Accent-colored text | Links and accent labels on surfaces | Text on `accent_fill` |
| `accent_wash` | Soft accent background | Selected rows and quiet highlights | Full-page backgrounds |
| `on_accent` | Text on `accent_fill` | Button labels | Page text |
| `success` | Success state | Named success copy | Done states on Signal Workbench, which stay plain words |
| `warning` | Warning state | Named warnings | Decoration |
| `danger` | Danger state | Destructive actions and errors | Ordinary secondary buttons |
| `info` | Informational state | Named information | Primary actions |

`--line` and `--line-subtle` are not interchangeable. A page that draws table chrome with `--line` reads as a wireframe. A form that draws input borders with `--line-subtle` fails the interactive-outline rule.
