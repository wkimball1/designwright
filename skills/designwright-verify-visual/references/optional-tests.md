# Optional tests

Three tests that go further than looking at screenshots. None of them starts unasked. The agent offers the ones that fit, and the owner decides.

| Test | Offer it when | Cost | Gain |
| :--- | :--- | :--- | :--- |
| Script checks | a new screen or a big redesign is built | roughly 10,000 to 20,000 tokens, no extra session | finds cut-off or overlapping text, low contrast, and small or unnamed controls that a glance misses |
| Hands-on test | a dense work tool: tables, queues, or forms people use all day | one fresh agent session per try | shows whether someone new can finish the real jobs |
| Side by side | two directions or versions are close and nobody can say which is better | one fresh session on another model | a pick made without knowing which is which |

## Offering

- Ask once per piece of work, in one question that names the test, its cost, and its gain. Example: "This is a dense work tool. Run a hands-on test? Cost: one extra agent session. Gain: we see whether a new person can finish the five main jobs."
- When several fit, put them in that one question and let the owner take any, all, or none.
- Do not offer them for a bug fix, a copy edit, a single component, or any other small change.
- Read `.design/decisions.md` first. After a no, do not offer again for this work unless the owner raises it. On a no or no answer, carry on with the standard loop and log the answer.
- If the owner asks for a test by name, run it.

## Script checks

1. Load [`../scripts/page-checks.js`](../scripts/page-checks.js) into the page without copying it into a tool call each time, because it is about 4,000 tokens long. If the project already has Playwright, use `page.addScriptTag({ path })`. Otherwise serve the `scripts` folder on localhost and add it to the page as a `<script src>` with one short evaluate call. If the page's security policy blocks that, pass the file's contents to evaluate once. Load it again after a reload. Never ship it with the product.
2. Call `() => window.designwrightPageChecks()` once for each width (390, 768, 1440), each theme, and each state that matters: loaded, after opening the main item, empty, and failed.
3. Call it again with rough data: the longest name the product allows, a long note, a large amount, and a list three times as long. Most faults show up here. Use made-up data, never real client records.
4. Look at the spot before fixing anything. A finding is a lead, not a verdict. `notMeasured` lists text over pictures or gradients, which needs a look by eye.
5. Check by hand what a script cannot see: a visible focus ring on every control, a sign of loading while data is on its way, a clear message and a working retry when it fails, and the same number for the same fact everywhere.
6. Fix in one batch, then run the same calls again. Report counts before and after.

The script needs a web page. For a desktop surface, use the non-browser profile instead.

## Hands-on test

1. Write five to eight jobs a real user would do, each with an answer that can be checked: a value to find, or a change to make. Include one that the data makes tricky, such as two records with nearly the same name, and one failure, such as a save that does not go through the first time. Decide what counts as right before the test starts.
2. Give a fresh session the running page and the jobs. It never sees the code, the design notes, or the expected answers, and it is told to say so when the screen does not tell it something.
3. It works only through the screen: look, click, type, scroll. It records each job as done or given up, and what on the screen got in the way.
4. Grade from what was really saved and from the known answers. A tester that says "done" proves nothing.
5. Fix what caused a wrong or missed job, then repeat with a new session, not the same one. If every job was right the first time, stop: more tries cost more and tell you nothing.

Use a made-up data set and a test copy. Never point the tester at live accounts or real records.

## Side by side

1. Take the same screens of both versions with the same data, at the same sizes and themes.
2. Label them 1 and 2 at random, with no names, notes, or hints about which is newer.
3. Ask a fresh session, on another model where the host has one, which it would rather use for the stated job and why. "No difference" is a full answer. Do not ask for scores out of ten.
4. Ask again with the order swapped. If the answer changes, count it as no difference.
5. Show the owner both versions and the result. The judge advises and the owner picks. When the owner disagrees, the owner's pick stands and is logged.

## Evidence so far

On 15 trial pages made by a strong model, testers finished every job on every page, and most of the faults that turned up came from long names in rough data. So expect the script checks with rough data to pay for themselves most often, and the hands-on test only on screens that are dense or unusual. The judge gave the same answer in both orders for 21 of 24 pairs. Whether it agrees with a person has not been shown yet. `page-checks.js` caught all 13 faults planted in a test page, in a stand-in browser. It has not yet been run in Chrome, Firefox, or Safari.
