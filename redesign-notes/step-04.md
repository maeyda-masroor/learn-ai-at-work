# Step 04: One Job, Three Deliverables

Branch: `bootcamp-redesign`. Status: **edited** (15 December 2026), approved by Muhammad ("go ahead with 04") after one proposal. Waiting for his review, then he commits on `bootcamp-redesign`.

Rule we keep: **every competency and every check stays.** Only how each check is done changes. Practice questions (17) are untouched.

## 1. Already covered elsewhere: skip or point back

| What Step 04 does now | Already covered in | Proposal |
| --- | --- | --- |
| 1. Sync fork and pull, open the project | Step 03, instructions 1 and 3 | One line: "Get your copy up to date and open your project's main chat, as in step 03". Use the space to set up the log |
| 2. Check Settings → Capabilities → Create and edit files | Step 00, A6 (on by default; one-line fix) | Cut. One line in the free-route box: "If Claude says it can't make files, see Step 00, A6" |
| Facts box: date, days overdue, bands, Rosa, disputed, "memo cites 4 and 5" | Copperleaf README "Receivables in five minutes", read in step 03 | Keep date, bands link, Rosa and disputed (4 short lines). "Memo cites 4 and 5" moves into the memo prompt |
| Why this step matters (2 paragraphs) | Step 03 showed the job; README glossary defines artifact | 3 lines: one set of facts, three shapes; artifact vs copy in one sentence |
| What you will learn (7 bullets) | Key concepts and the 🎯 line say the same | 4 bullets |
| Hand total of open amounts | Step 03 taught "select the column, read the sum" | Same move, no re-teaching. And reuse step 03's checked cash total (31,367.91) as a tie-out (see 2) |
| Ask Claude for every policy quote, check two | Step 01's project rule already makes Claude name the section and quote the line; Step 01 checked 4.1 | Memo comes with quotes. 4.1 isn't checked again; only section 5 lines are new |
| Harbourline's total | Step 00 check 5 (C001 = 10,211.79, in NOTES) | Harbourline paid nothing last week, so its row in the sheet's summary should equal the Step 00 figure. Free check of the per-customer summary |
| Click paths: connectors, incognito, a fresh thread | Step 00 "Finding things in the apps" | Link only |
| ➕5a "type your own SUM in the sheet" | Same as the hand total in 4 | Cut that item; keep Ask Claude about a cell and Version history |
| Writing 7 NOTES lines on memo and slide edits | Step 01 pattern: Claude logs as you go | Each edit is logged with `Log:` (it is also a check: no figure moved) |

## 2. How each check gets easier

One idea: **check the figures once, at the source, then compare every deliverable with those checked figures, never with each other.** (The step's own practice questions 2 and 8 teach this, but today's "All three agree" check compares the outputs with each other.)

| Check | What the learner does now | Easier way |
| --- | --- | --- |
| Grand total | Adds up figures.csv by hand | Claude gives a **roll-forward**: open before payments − applied = open now, and applied + unallocated = cash received. The learner selects the `amount_open` column (sum = open now) and adds two numbers to see they equal step 03's checked 31,367.91. Ties the step to checked work, accountant-style. (Verified: 65,832.94 − 28,954.69 = 36,878.25; 28,954.69 + 2,413.22 = 31,367.91) |
| Payments really applied | Pick a paid invoice and INV-4197 | Ctrl/Cmd+F in figures.csv for the edges: INV-4197 (gone, Rosa), INV-4247 (part payment, 50.50 left), INV-4199 (own line, disputed). Three finds, no reasoning to redo |
| One age by hand + the rule | Same | Same (the oldest invoice, a date calculator), then Claude states its rule in one line; compare with the prompt |
| Sheet uses formulas | Click a band total | Same, plus Harbourline's summary row = Step 00's 10,211.79 (reuse) |
| Policy claims in the memo | Claude lists sections; open two | Claude lists each claim with section and exact line (rule 1). Find the section 5 lines with Ctrl/Cmd+F; 4.1 was checked in step 01. Then the two questions: is it the rule in force (not Appendix A), and does the memo say everything the line says? (Don't name the gaps; 4.3 "Owner told the same day" for a limit above 10,000 is the one to find.) |
| All three agree + no rounding | Compare sheet, memo, slides with each other | Compare **each** with the checked figures already in my-checks.md: total owed and overdue total, unrounded. Done right after each deliverable, so Check it is one read of the log |
| No figure moved after an edit | "Check no figure moved" after 7 edits | Only two figures to glance at (total owed, overdue); log `Log: memo edit, comment: ... figures unchanged` |
| Still private | Share on each (➕7a, but a core box) | Merged into instruction 7 (copies): one look at Share on each before saving copies. Core, 2 minutes |
| Copies match | Separate box | Merged into instruction 7: open each copy, find the total owed |
| Check it (10 boxes) | Hunt again at the end | Boxes stay; most are ticked from rows already in my-checks.md |

Two AIs agreeing is not proof: no check asks Claude to confirm Claude. Every comparison is against a figure a person checked (step 00, step 03, or this step's roll-forward).

## 3. Competencies, practised and evidenced

| Competency | Practised | Evidence | Gap and fix |
| --- | --- | --- | --- |
| Choose the form for the reader (skills map: Output Adaptation) | Sheet, memo, slides | The three artifacts and copies | Today the prompts decide everything, so the learner never judges fit. **Fix:** one reader question per deliverable (sort it? decision in a minute? one point per slide?) drives the first edit, and NOTES asks "which reader, and what I changed for them" |
| One set of figures, true in every shape | Figures first, then three shapes | my-checks rows: each deliverable vs checked figures | Fixed above: compare with the source, not each other |
| Check figures at the source | Roll-forward, column sum, edges, one age | my-checks rows | None |
| Exact figures need code | Sheet formulas | Formula click | None |
| Artifact vs copy | Copy demo | Log row | None |
| Ways to edit a doc, deck, sheet | 4 + 3 (+ ➕ sheet) | Log rows (was NOTES lines) | None |
| Check policy claims | Quote and find | Log row | Added the two questions (in force? anything left out?) |
| Share and privacy (Domain 6) | Share check | Log row | Was optional but checked in Check it; now core |
| Connector vs upload | ➕ dashboard | dashboard-note.md | None (optional, paid) |
| **Building the Worker** | — | — | **New:** the figure check becomes rule 4 in the project instructions, tested in a fresh thread |
| Self-directed learner | Reflection | NOTES | Claude asks the three questions one at a time and records them |

## 4. Story arc

Monday 2 November. Rosa has decided. **(1)** You settle one true set of numbers and tie it to last week's cash, checked in step 03. **(2)** You turn it into three things for Amira: a sheet she sorts, a page she reads, slides she shows the bank, and read each as she would. **(3)** You keep copies, still private. **(4)** Your Worker learns its fourth rule: every figure comes from the checked file, exactly, with the file named. **(5) See it work:** in a fresh thread, Amira asks for one slide for the bank. Your Worker builds it from figures.csv, unrounded, names the file (rule 4), and quotes 4.1 for the hold on its own (rule 1). You compare it with your checked figures. Amira's Monday pack is ready, and your Worker keeps four rules.

## Worker rules: numbering and overlap (coordinator note, 15 Dec)

Rules are numbered in step order: 1 quote the line (Step 01), 2 sections plus rules in force (Step 02), 3 control totals at the top of every job report (Step 03), **4 (this step): every figure in a deliverable comes from the checked figures file, exactly as written, with that file named on it.**

No overlap with rule 3: rule 3 is about the **report of a job** (what went in and came out, and what was left for a person). Rule 4 is about **deliverables for a reader** (where each figure comes from, no rounding, source shown). They work together: thanks to rule 3, instruction 2's figures job already opens with its control totals, so the prompt only names the roll-forward it wants (open before, applied, open now; applied plus unallocated). The fresh-thread test checks rule 4 (a slide for the bank), not rule 3.

## 5. Lean prompts (drafts)

**1. Log**
```text
I'm doing Step 04. Create step-04-three-deliverables/work/my-checks.md with a table: Check, How I checked, Result. When I write "Log:" and describe a check or an edit, add a row with the first two columns, then ask me for the result and write my words. Do this here, without starting a thread. Never commit or push.
```

**2. Settle the figures** (same job, adds the roll-forward)
```text
Step 04: settle the figures. Make no deliverables yet.
Start from copperleaf/invoices.csv (the ledger before last week's payments). Apply the payments marked "matched" in step-03-first-whole-job/work/claude/payment-matches.csv (with any correction in step-03-first-whole-job/work/my-checks.md) and the three Rosa approved in step-04-three-deliverables/start/rosas-decisions.md, exactly as she says. Leave every other payment unapplied.
Save step-04-three-deliverables/work/claude/figures.csv: every invoice still open on Monday 2 November 2026, with customer, invoice date, due date, amount open, days overdue (2 November minus the due date) and age band (not yet due, 1-30, 31-60, 61-90, over 90). Disputed invoices get their own line, not a band.
Then show me: open before the payments, minus applied, equals open now; applied plus unallocated; each band total; the disputed total; the five customers who owe most. Don't change the copperleaf folder. Never commit or push.
```

**3. Check the figures** (the rule question)
```text
In one line: how did you work out days overdue and the age band?
```

**4. Sheet:** today's prompt, unchanged. **5. Memo:**
```text
Using only figures.csv and copperleaf/policies/credit-and-collections-policy.md, write a one-page doc to Amira called "Overdue accounts memo". Cover the total owed, how much is overdue, and each account with an invoice more than 30 days overdue: what sections 4 and 5 call for now. Recommend nothing the policy doesn't support, and mark what needs Rosa's or Amira's decision. Don't save a file yet.
```
Check prompt: `List every policy claim in the memo, each with its section and exact line.`

**➕5a, 6 (slides), 7 (copies):** today's prompts, trimmed by a few words.

**8. Finish, keep a rule, see it work**
```text
Help me finish step-04-three-deliverables/NOTES.md. Write the three artifacts' names and where their copies are. Then ask me one at a time, push back once on a vague answer, and write my words:
1. Which reader each deliverable is for, and one thing I changed to suit them.
2. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
3. How many hours this step took.
4. What I learned.
5. What was hard, and how I got past it.
6. What I'll learn next on my own.
Then suggest one line for our project instructions that makes this step's main check automatic, such as "Take every figure for a deliverable from the checked figures file, exactly as written, and name that file on it." Show it; don't add it yourself.
```
Then, after adding the line, in the main chat:
```text
In a new thread that sees only this message: Amira wants one slide for the bank on what customers owe Copperleaf as of 2 November 2026, and whether any account goes on hold.
```
The learner compares the slide with the checked total and overdue total, unrounded, the file named, and the hold quoted from 4.1.

## 6. Section table

| Section | Competency | Check now | Proposed check | Min before → after |
| --- | --- | --- | --- | --- |
| Opening, Learn first, Why, What you'll learn/make, Key concepts | Orientation | — | Trimmed (summary 2 lines, facts box 4 lines, Why 3 lines, 4 bullets); each concept gets a 5–7 word analogy (artifact = a live document on Claude's shelf; copy = a photocopy that never updates; connector = a pipe to the live source; age band = buckets by how late) | 12 → 7 (reading links unchanged) |
| 1 Sync + open | Setup | — | One line pointing to step 03 + log set-up prompt | 5 → 4 |
| 2 Capabilities | Setup | Open Settings | Cut (Step 00 A6) | 5 → 0 |
| 3 → 2 Settle figures | Brief one source of truth | — | Same job, adds roll-forward | 15 → 15 |
| 4 → 3 Check figures | Verify at source | Hand total, one age, two payments | Roll-forward (column sum + step 03 tie-out), three Ctrl/Cmd+F edges, one age + rule. Logged | 25 → 12 |
| 5 → 4 Sheet | Form for reader; formulas | Click a total | Same + Harbourline = Step 00 figure; reader question | 10 → 10 |
| ➕5a → ➕4a | Edit a sheet | Ask, SUM, history | Ask + history (SUM cut) | 10 → 7 |
| 6 → 5 Memo | Form for reader; policy claims | Policy check at the end | Quotes come with the memo (rule 1); find section 5 lines; in force? left out?; figures vs checked | 10 → 15 (check moved in) |
| ➕6a → ➕5a | Four ways to edit a doc | 4 edits + 4 NOTES lines | 4 edits, each logged; the reader question is the first edit's purpose | 30 → 20 |
| 7 → 6 Slides | Form for reader; agree | 3 edits, present, NOTES lines | Same + figures vs checked, unrounded, logged | 25 → 20 |
| ➕7a Share | Privacy (Domain 6) | Optional but a core box | Merged into copies, core | 5 → 2 |
| 8 → 7 Copies | Artifact vs copy | Save, open, demo | Same + total owed in each copy; private check | 15 → 12 |
| 9 Check them | Verify | 10 boxes, written up | Cut as an instruction; Check it is one read of my-checks.md | 30 → 5 |
| New 8: finish, rule, see it work | Worker rule; reflection | NOTES written alone | One prompt asks one at a time; rule 4; fresh-thread slide | 15 → 15 |
| ➕10 → ➕9 Dashboard | Connector vs upload | Query 3 questions + total | Same; Settings path → link to Step 00 Finding things | 40 → 35 |
| ➕11 → ➕10 One more artifact | Choose a form | NOTES line | Same | 20 → 20 |
| ChatGPT (optional) | Second app | Same checks | Prompt numbers updated | — |
| Check it + answer box | Verify before keeping | 10 boxes | Same boxes, ticked from the log; answer box adds the roll-forward lines | (in 9) |
| Practice questions | Exam | — | Untouched | — |
| Keep it, checklist | Commit | — | Checklist matches the log and rule | 10 → 10 |

**Time (work only):** core path about 2h55 → about 2h05; full route about 4h → about 3h. Step's own ⏱️ and ⭐ lines become **about 4 to 5 hours** and **about 1½ to 2½ hours**. README/AGENTS totals not touched (done together later).

## 7. Stale app facts

1. Instruction 2: "Create and edit files must be on" is a default now (Step 00 A6, checked 14 Dec 2026). Cut.
2. "Edit with Claude (your app may show Ask Claude)": the book saw **Ask Claude** on 17 Nov 2026. Say Ask Claude.
3. Sheet: "right-click and choose Ask Claude": the book says select cells and ask Claude about them. Match the book.
4. Share: on the Free plan sharing may be link-only or missing (book, 11 Nov 2026). Add half a line.
5. Connector path "Settings → Plugins": link Step 00's Finding things instead of repeating it.
6. "Artifacts tab in the sidebar": not in Step 00's Finding things. Knock-on (shared file).

## 8. Knock-ons in shared files (listed, not edited)

- docs/ccao-f-skills-map.md: Output Adaptation "4 (5 to 7)" → "4 (4 to 6)"; Connector row "4 (10, optional)" → "4 (9, optional)".
- docs/student-guide.md line 436: "instructions 1 to 4" → "1 to 3". Line 434 description still true.
- AGENTS.md line 146: "(instruction 6a)" → "(instruction 5a)". AGENTS Step 04 mention of the Worker's fourth rule, if wanted.
- Step 00 Finding things: add "Artifacts tab" and "Share an artifact".
- Hour totals (first win "15 to 20 hours", milestones): later, together.
- Later steps can assume rule 4 (figures from the checked file, unrounded, named).

## Final state

- **Instructions:** 10 (was 11): 1 open project + log, 2 settle figures (adds roll-forward), 3 check figures (column sum, tie to step 03 cash, three Ctrl/Cmd+F edges, one age + rule, then a "checked figures" log row), 4 sheet (formula + Harbourline = Step 00 C001 + reader question), ➕4a sheet edits, 5 memo (figures vs checked; section 5 quotes found; in force? left out?), ➕5a four doc edits for the reader, 6 slides (three edits, figures vs checked, unrounded, present), 7 Share check + copies (copies show checked total; copy demo), 8 finish NOTES + rule 4 + fresh-thread bank slide, ➕9 dashboard, ➕10 one more artifact.
- **Checks:** every check is logged in `work/my-checks.md` as it is done (Claude writes rows, the learner gives results). Check it is 8 boxes, one read of the log. Answer box adds the roll-forward (65,832.94 − 28,954.69 = 36,878.25; + 2,413.22 = 31,367.91), INV-4141 at 72 days, Harbourline 10,211.79, and the 4.3 point (limit 25,000, Owner told the same day).
- **Worker:** fourth rule, "Take every figure for a deliverable from the checked figures file, exactly as written, and name that file on it." Tested in a fresh thread (bank slide). Separate from rule 3 (control totals on job reports).
- **Prompts:** drop "never commit or push" and "don't change copperleaf" (project instructions cover them, pattern 32); one line says so. Instruction 2 tells the learner to reply Go ahead to the plan.
- **Stale facts fixed:** Capabilities instruction cut (Step 00 A6 link in the free-route box); "Ask Claude" (Anthropic calls it Edit with Claude); sheet cells "select and ask Claude"; Free-plan Share caveat; connectors link Step 00's Finding things.
- **Time:** ⏱️ 5–6 h → 4–5 h; ⭐ core 2–3 h → 1½–2½ h. README/AGENTS hour totals and the 🎉 first-win hours untouched.
- **Length:** words before Practice questions 3,840 → about 4,070: the checks moved from Check it into the instructions, and prompts now do the recording the learner used to write. Practice questions (17) untouched.
- **Files changed:** step-04-three-deliverables/README.md, redesign-notes/step-04.md, redesign-notes/patterns.md (appended as 30–33, now 33–36).

## Learner's-eye review (done)
- Instruction 3 says what "open now" is and where the step 03 total lives; the oldest invoice is found by sorting, not named.
- The Harbourline check tells the learner how to confirm "paid nothing last week" themselves.
- The memo check doesn't give away the 4.3 gap; the answer box does.
- ChatGPT part: second run compared with the checked Claude run; ChatGPT-only learners run instruction 3 on their own run.

## Fixes from the Step 01 learner test (15 December 2026)

Muhammad asked to apply the Step 01 test's findings to similar spots here (`step-01-learner-test.md`). Applied to the README, waiting for his review.

| Where | Step 01 finding | Fix in Step 04 |
| --- | --- | --- |
| Intro, 1 | The main chat can't reach the computer's files | The whole step runs in one thread, "Step 04", started from the main chat; the log lives there. "Several Log: rows at once is fine"; "Never fill in Result yourself" |
| 2 | Connectors stay on and answered from another company's file | The figures prompt says "Use only these files, no connectors or web search" |
| 2 | Code may not run | Fallback after the prompt: can't run code or create files → Step 00 A6; exact figures need code. (Moved from the free-route box) |
| 5 | Ctrl+F fails on bold text in raw .md | Open the policy in the fork on GitHub; search 3 or 4 words from the middle of the line |
| 5, 6, Check it | Opus added a payment plan the policy didn't give | New question: does any line go beyond the policy? (memo, and slide 5's decisions) |
| 8 | Claude answered for the learner | "Ask me; don't answer for me" on the reader question |
| 8 | A fresh thread already did well before any rule; the main chat's summary hid the detail | Ask the bank-slide question **before** adding the rule (baseline), then again after; read the thread's own reply and slide; log both. The fresh-thread prompt says "only the files in this folder, no connectors or web search" |
| — | Model switch + Retry; incognito ghost icon | Not used in Step 04 (no model comparison, no incognito) |

Also fixed: the device copy had missed the "reply Go ahead" line from the first edit (a stale copy); the device and project copies now match.

## Final lean pass (15 December 2026)

Muhammad: "improve now, we finalize till 04". One pass, no proposal round. Every competency and every check stays.

| Where | Change | Saves |
| --- | --- | --- |
| Learn first | 9 links → 4 core reads ("One job, three deliverables" first; Sheets, Docs, Slides each just before its instruction); Build Something, Data, Design and Whiteboard move to a one-line pointer for the optional 9 and 10 | about 20 min of reading |
| What you will make, Key concepts | 8 bullets → 6; "Days overdue" (in the facts box) and "Deliverable" cut | reading |
| 5 Memo | The prompt now asks for the decisions list at the top (reader fit) and a Sources list with section and exact line, so no separate claims prompt and no second chat edit | 1 prompt, about 5 min |
| ➕5a | Four ways kept, one line each; the chat edit is "the biggest change your reading found" (no fixed prompt) | about 5 min |
| 6 Slides | Amounts on the bars and "never rounded" go in the first prompt; the three ways are one sentence; the chat edit fixes what the reader question found | 1 prompt, about 5 min |
| 7 Copies | Demo and fallback said in half the words; open each copy and find the total | about 3 min |
| Intro to Do it | Thread, rules and log in 3 sentences | reading |

**Times:** ⏱️ 4–5 h → **3½–4 h**; ⭐ core 1½–2½ h → **1½–2 h**. README/AGENTS totals still untouched (done together later).
**Status:** final for Muhammad's review; he commits on `bootcamp-redesign`.
