# Page checks and optional tests

Script checks from `scripts/page-checks.js` are the default measurement pass for a UI change. Hands-on and side-by-side tests stay optional. None of these run as a GitHub Action; they run locally in the agent's own browser so they do not spend the owner's Actions minutes.

| Test | When | Cost | Gain |
| :--- | :--- | :--- | :--- |
| Script checks (default) | any UI implementation or material UI change | roughly 10,000 to 20,000 tokens, no extra session | finds cut-off or overlapping text, low contrast, overflow, and small or unnamed controls |
| Hands-on test (optional) | a dense work tool: tables, queues, or forms people use all day | one fresh agent session per try | shows whether someone new can finish the real jobs |
| Side by side (optional) | two directions or versions are close and nobody can say which is better | one fresh session on another model | a pick made without knowing which is which |

## Script checks (default)

1. Load [`../scripts/page-checks.js`](../scripts/page-checks.js) into the page without copying it into a tool call each time. If the project already has Playwright, use `page.addScriptTag({ path })`. Otherwise serve the `scripts` folder on localhost and add it as a `<script src>`. If the page's security policy blocks that, pass the file's contents to evaluate once. Load it again after a reload. Never ship it with the product.
2. Call `() => window.designwrightPageChecks()` once for each width (390, 768, 1440, 2560), each theme, and each state that matters: loaded, after opening the main item, empty, and failed. At 2560, the script also flags unrestrained prose wider than 90ch.
3. Call it again with rough data: the longest name the product allows, a long note, a large amount, and a list three times as long. Use made-up data, never real client records.
4. Look at the spot before fixing anything. A finding is a lead, not a verdict. `notMeasured` lists text over pictures or gradients, which needs a look by eye.
5. Check by hand what a script cannot see: overlay dismissal, focus return, icon theme toggle, loading/empty/error/success feedback, and a visible focus ring. Use the offline recipes in `recipes/` when screenshot or network access is blocked.
6. Fix in one batch, then run the same calls again. Report counts before and after.
7. Score the UX rubric in `rubrics/ux-rubric.md` after the invariants pass.

The script needs a web page. For a desktop surface, use the non-browser profile instead. When the work environment cannot open screenshots or reach the network, implement from the offline recipes and record visual verification as blocked rather than passed.

## Offering the optional tests

- Ask once per piece of work, in one question that names the test, its cost, and its gain.
- When several fit, put them in that one question and let the owner take any, all, or none.
- Do not offer them for a bug fix, a copy edit, a single component, or any other small change.
- Read `.design/decisions.md` first. After a no, do not offer again for this work unless the owner raises it. On a no or no answer, carry on with the standard loop and log the answer.
- If the owner asks for a test by name, run it.
- Never start a hands-on or side-by-side test unasked.

## Hands-on test

1. Write five to eight jobs a real user would do, each with an answer that can be checked. Include one tricky data case and one failure. Decide what counts as right before the test starts.
2. Give a fresh session the running page and the jobs. It never sees the code, the design notes, or the expected answers.
3. It works only through the screen and records each job as done or given up.
4. Grade from what was really saved and from the known answers.
5. Fix what caused a wrong or missed job, then repeat with a new session. If every job was right the first time, stop.

Use a made-up data set and a test copy. Never point the tester at live accounts or real records.

## Side by side

1. Take the same screens of both versions with the same data, at the same sizes and themes.
2. Label them 1 and 2 at random, with no names or hints about which is newer.
3. Ask a fresh session which it would rather use for the stated job and why. "No difference" is a full answer.
4. Ask again with the order swapped. If the answer changes, count it as no difference.
5. Show the owner both versions and the result. The judge advises and the owner picks.

## Evidence so far

On 15 trial pages, most faults came from long names in rough data, so default script checks with rough data pay for themselves most often. `page-checks.js` caught all 13 faults planted in a test page, in a stand-in browser. It has not yet been run in Chrome, Firefox, or Safari.
