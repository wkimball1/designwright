# Optional Carbon Index hook

Use this only when both `DESIGN_LIBRARY_URL` and `AGENT_API_TOKEN` are set. If either is missing, or the request fails, fall back to local `kits/` and `recipes/` with no error.

## Online

1. `GET {DESIGN_LIBRARY_URL}/api/v1/taste` with `Authorization: Bearer {AGENT_API_TOKEN}`. Treat `prefer`, `avoid`, and `reference_use` as constraints.
2. `GET {DESIGN_LIBRARY_URL}/api/v1/interactions` for working examples. Prefer L1 and L2 rows.
3. To preview a kit or Creative Theme, `POST {DESIGN_LIBRARY_URL}/api/v1/interactions/:slug/variation` with that theme's `carbon_index_tokens` for the active light or dark mode. The token block already matches Carbon Index: `accent`, `bg`, `fg`, `muted`, `danger`, `success` as `#rrggbb`; `radius` and `space` as `0-99px`; `duration` as `0-9999ms`; `ease` as `linear|ease|ease-in|ease-out|ease-in-out`.

Do not copy a reference look, logo, or signature. Inspiration is principle-level only.

## Offline or at work

Skip the network. Use `kits/` and `recipes/`. A missing URL, token, or failed request is not a blocker and must not raise.
