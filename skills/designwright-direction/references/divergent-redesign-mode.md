# Divergent Redesign Mode (optional)

An optional way to run Direction for a big redesign. It never starts unasked: the agent offers it when it makes sense, and the owner decides.

## When to offer it

Offer the mode before directions are drawn, or when the owner rejects every proposed direction, if one of these is true:

- a new product, or a product getting its first real identity;
- a major redesign that changes the primary flow or navigation, not only the styling;
- the owner has rejected the current look, or says designs all look alike;
- the owner asks for options from more than one designer.

Do not offer it for a bug fix, a single component, a token-aligned change, a copy edit, or work under a direction already approved. Offer it once per piece of work: read `.design/decisions.md` first, and after a no, do not offer it again unless the owner raises it.

Ask in one question that names the cost and the gain, for example: "Big redesign: run the optional divergent mode? Cost: about six extra agent sessions and a longer wait. Gain: two independent directions, cross-critiqued, with a blind pick."

**On a yes,** run the procedure below. **On a no,** or no answer, run the normal Direction procedure (auto-pick a Base Kit for an unbranded project; do not stall on a 2-3 visual picker), record the answer in `.design/decisions.md`, and continue.

**Evidence so far:** this mode has been run on one project (a data-dense utility used on desktop and phone). The owner accepted its result, but one run is not proof. Treat every step as a practice to test, record what helped in the project's redesign record, and propose an entry for the Designwright source repository's `docs/taste-ledger.md`.

## Roles

| Role | Does | Never |
| :--- | :--- | :--- |
| Brief author | Writes one brief and one shared fixture set for both designers | Designs |
| Designer A, Designer B | Each draws one direction, working apart | Opens the other designer's work |
| Cross-critic | Critiques one direction in a fresh session | Is either designer, redraws, or sees the other direction |
| Fresh reviewer | Picks, mixes, or proposes its own direction | Learns who made which direction before deciding |
| Owner | Approves the final direction | Does the critiquing |

Run the designers on different models where the host offers more than one. Each direction is critiqued by a fresh session on the other designer's model, never by the other designer, so the two passes do not share blind spots.

**Single-model fallback:** when only one model is available, use separate sessions with no shared context for every role, give each designer a different stated starting thesis, and record that the run used one model and that its directions are likely to be less different.

## Procedure

1. **Write one brief.** Include the owner's goals, the product rules that must hold, the anti-references (looks the owner has rejected and the project's `DESIGN.md` bans), the required screens and states, and the current structure (tabs, steps, navigation) by name. Turn any brand comparison from the owner into qualities at the level of principles, as [`comparative-reference-intake.md`](comparative-reference-intake.md) requires; never name a brand as the target. Tell the designers to question that structure and the flow, not only the styling: a better flow beats a better skin.
2. **Share one fixture set.** Every designer draws the same made-up data, never real user or client records: names, counts, values, and the cases that need a person. Before anyone draws, check the fixtures for facts that disagree, such as totals that do not add up, dates that do not fit the format shown, or one record described two ways. Fix them in the brief. When a disagreement is found later, send the same correction to everyone still working.
3. **Draw pictures before code.** Each designer renders static mockups, not product code, of every required screen on each surface the UX spec's ergonomics matrix requires (normally phone and desktop), in dark and light themes where the product has them, with dark drawn on its own rather than inverted. Every picture is looked at after the first pass and again after the last change. A screen nobody looked at does not count as drawn. Each direction names its component needs in `project-local -> approved private -> approved curated external -> new` order; a picture is not permission for a new primitive.
4. **Give each color one meaning.** Each direction states what every accent and status color means, one line each, before the pictures are judged. The critic flags any use that breaks a stated meaning, such as a warning color used for decoration or one color meaning both done and selected.
5. **Cross-critique once.** The cross-critic follows `designwright-independent-critique`, using its finding format and severities (blocker and high are must fix, medium is should fix, low or opinion is taste). For a pictures-only packet, the runtime items in its packet check (DOM, console, network) do not apply. The critic looks at the pictures before reading the designer's reasons, and lists three to six things to keep.
6. **Revise once.** Each designer fixes every must-fix, fixes the rest where the critic is right, and writes down each point turned down with its reason. This is the only round of changes; a must-fix still open afterwards goes to the owner.
7. **Decide blind.** Label the directions 1 and 2 at random and strip model names and author notes. A fresh reviewer reads both directions and their pictures and writes a decision before reading any critique: pick one, mix them into one direction with a single stated idea (not a pile of both), or propose its own. It then reads the critiques and notes anything that changed its mind. A mix or its own proposal is drawn and looked at like the others before the owner sees it; it gets no second revision round.
8. **Ask the owner.** The owner sees the chosen direction and both originals' pictures, and approves through the normal Direction contract, which lists the alternatives and why each was rejected. The mode ends there; implementation follows `designwright-ui-loop`.

## Kept record

Keep these in the project's redesign record (for example `.design/redesigns/<id>/`), not in the product:

- the brief and every prompt given to each role;
- the fixture set and every correction made to it;
- the don'ts: rejected looks, bans, and anti-references;
- each critique, each designer's fixed and turned-down lists with reasons, and the reviewer's decision;
- the final values: color meanings and values, type roles, sizes, and spacing;
- anything invented for the pictures, weak points, and open questions for the owner.
