# Recipe microcopy

Use domain-native words. Never ship lorem ipsum.

## Chrome and controls

- Never apply a box border to a bare global `button` selector.
- Action buttons use `.btn`, `.btn-primary`, and `.btn-secondary`.
- Sidebar links, sortable table headers, clickable cell IDs, inline edit values, and mobile sheet touch rows stay borderless.
- Structural hairlines (cards, table rows, sidebar edges, section dividers, sheet rows) use `--line-subtle`. Interactive control outlines (inputs, selects, focusable control borders) use `--line`.

- Empty: "No conversions yet. Drop a CSV to start." not "Nothing here."
- Loading: "Checking 128 rows…" not a lone spinner.
- Error: "Export failed because the file is locked. Retry." not "Something went wrong."
- Success: "Saved 12 column mappings." not "Done."
- Validation: "Amount must be a number." next to the field.
- Theme toggle: `aria-label="Switch to dark theme"` on a sun/moon icon. Never a "Dark mode" text button.
- Overlay close: `aria-label="Close"` plus Escape, backdrop, and the visible close control.
- Bulk bar: "3 selected" plus Select all / Deselect. Keep Delete visually apart.
- Undo: "Archived tax map." with an Undo control. No upfront confirmation modal.
- Command palette: "Filter commands" and a named shortcut key-cap on each row.
- Filter recovery: "No invoices match these filters." plus "Clear all filters." Distinct from "No conversions yet."
- Destructive confirm: "Delete 14 records?" naming the workspace. Cancel stays focused.
- Inline save: "Saving…" then "Saved", or "Error — Retry".
- Diff counters: "4 matched · 2 changed · 1 added · 1 removed."
