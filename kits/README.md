# Base kits and theme modes

Six starting kits live here. Each kit has `kit.json` (semantic tokens, a 4-part accent set, open-licensed font pairings, and `carbon_index_tokens`) and `tokens.css` (light and dark). Validate any kit or creative theme before UI code is written:

```text
python tools/validate_theme.py kits/crisp-utility
```

## Theme modes

- **Base Kit.** Auto-picked from the app profile. Unbranded new projects do not stall on a 2-3 direction picker.
- **Kit Remix.** Start from a base kit and swap palette, typography, or density. Re-run the validator.
- **Creative Theme.** Synthesize an original, domain-tailored theme. It must pass the same validator.

## Save a custom theme

1. Write `theme.json` with the same shape as a kit (`color.light`, `color.dark` including `accent_fill`, `accent_text`, `accent_wash`, and `on_accent`, type roles, spacing, radius, `themeToggle` of `icon` or `settings`, and `carbon_index_tokens`).
2. Run `python tools/validate_theme.py path/to/theme.json`.
3. If it passes, run `python tools/save_theme.py path/to/theme.json --id my-domain-theme`.
4. The validated copy lands in `kits/my-domain-theme/` for reuse.

Do not save a theme that fails contrast, surface separation, or anti-slop checks.
