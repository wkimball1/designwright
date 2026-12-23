# UX evaluation rubric

Use this after the ten invariants in `rules/invariants.md` pass. Score each row 0, 1, or 2. A hard invariant fail is a fail, regardless of score.

| Dimension | 0 | 1 | 2 |
| :--- | :--- | :--- | :--- |
| Job clarity | The primary action is unclear | The action is present but buried | A new user can name the job and the next step |
| State coverage | Missing loading, empty, error, or success | States exist but are generic | States name the domain and the recovery |
| Hierarchy | Competing titles or equal actions | One primary action, weak scan order | One heading, one primary action, quiet secondary |
| Feedback | Silent actions | Feedback is delayed or vague | Every action confirms, fails, or shows progress |
| Keyboard & focus | Pointer-only or lost focus | Reachable, weak focus return | Full path, visible ring, focus returns on close |
| Theme & contrast | Text toggle, weak contrast, or inverted dark | Themes exist, one pair is tight | Icon or settings toggle, AA in both themes |
| Density fit | Marketing chrome on a work tool, or cramped consumer UI | Mostly fits the profile | Matches the app profile's density and motion |
| Anti-slop | Cream-paper serif or purple-gradient SaaS | Neutral but generic | Domain-specific, kit-validated, no banned look |

`designwright-verify-visual` records the scores with the screenshot matrix. `designwright-independent-critique` uses the same rows and may not raise a score to hide an invariant fail.
