# Offline recipes

Each recipe is a self-contained HTML example. Open `recipes/preview.html` to try all 22 recipes with the six kits and the icon theme toggle. Every recipe record in `recipes/index.json` and `recipe.json` names the pattern, says when it fits, and says when not to use it.

| Recipe | What it is | Use it when | Avoid when |
| :--- | :--- | :--- | :--- |
| Modal dialog | A blocking modal for a short decision or form | The workspace must pause until the person finishes or cancels | The list behind the dialog must stay usable |
| Side drawer | A side panel that inspects one record while the list stays visible | Desktop row inspection | Phone-width stacks or full-viewport tasks |
| Toast feedback | A short confirmation or named failure | The result is already visible in the workspace | Field errors or blocking failures |
| Inline validation | A field-level error next to the control | The value can be judged as the person leaves the field | A server failure that needs retry |
| Empty state | A first-run empty collection with the next action | There are no records yet | Filters hid every row |
| Download and export | Export with loading, success, and named failure | The person needs a file of the current result set | A live view that should stay in the app |
| Icon theme toggle | A sun/moon icon for light and dark | Theme switching belongs in the header | A text button, or a rare preference that belongs in settings |
| Skeleton loading | Placeholder rows that match the final layout | The result shape is known before data arrives | A button action under 300ms |
| Error with retry | A named failure plus retry | A fetch, save, or export failed and can be retried | A validation error next to a field |
| Theme in settings | Theme choice inside settings | Marketing or content chrome must stay quiet | Operators switch themes often |
| Side-by-side evidence | Raw source beside parsed output | A wide workbench needs a person to compare evidence | Phone width, or nothing to compare |
| Contextual bulk-action bar | A bar that appears only after rows are selected | Actions apply to the current selection | Only one row can be acted on |
| Reversible undo snackbar | An optimistic update with timed Undo | Archive or status changes can be reversed | An irreversible delete |
| Command palette | Keyboard command list with search and key-caps | Operators jump and run frequent actions | Only a handful of actions already in chrome |
| Mobile bottom sheet | Thumb-zone sheet with full-width touch rows | A short picker at 390px | Cramped side-by-side bordered buttons, or a long editor |
| Progressive onboarding checklist | A quiet dismissible path to first value | A new workspace needs three to five steps | A modal tour |
| Active filter chips and zero-results recovery | Visible filters, live count, and clear action | A small set of reversible filters | A true empty collection |
| Blast-radius destructive confirm | Confirmation that names the target and blast radius | Delete or purge cannot be undone | Undo is still available |
| Inline edit and quiet auto-save | Click-to-edit with Saving, Saved, or Retry | A field can be corrected in place | A multi-field form or blocking review |
| Operational data table | Sticky header, pinned identity, sort, density, phone cards | Operators scan many comparable records | Fewer than five items or media cards |
| Profile, file, and record compare | Field-level comparison with a review flag | A person must judge mismatched business fields | A source-code patch review |
| Code comparison diff viewer | Split or unified multi-hunk source diff | A reviewer needs line numbers, gutters, and collapsed context | Business-field records |

Structural hairlines use `--line-subtle`. Interactive control outlines use `--line`. Action buttons use `.btn`, `.btn-primary`, and `.btn-secondary`. Sidebar links, sortable table headers, clickable cell IDs, and sheet rows stay borderless.
