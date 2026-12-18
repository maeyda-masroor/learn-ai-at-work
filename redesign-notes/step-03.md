# Step 03: Your First Whole Job

Branch: `bootcamp-redesign`. Status: **edited** (15 December 2026). Muhammad approved the proposal ("go ahead with 03"); the four open questions were taken as recommended (see Decisions). Waiting for his review, then he commits on `bootcamp-redesign`.

Rule we keep: **every competency and every check stays.** Only how each check is done changes. The practice questions (15) and the good/weak/failed examples stay.

## 1. Already covered elsewhere: skip or point back

| What Step 03 does now | Already covered in | Proposal |
| --- | --- | --- |
| Opening paragraph "Steps 1 and 2 showed you…" | Every step's position in the roadmap | Cut |
| 🎯 box: "the facts below are all you need, so you don't have to dig through the files" | Contradicts instruction 2, which has you read Copperleaf's README and do its quiz | Keep the facts (3 short lines). Drop the "don't dig" sentence |
| Facts box and the brief's Context say the same thing | Copperleaf README (Receivables in five minutes; quiz questions 5, 6, 7, 9) | Facts stay as the step's one-screen "how it works". The brief keeps only what the AI needs |
| Instruction 2's tour of the two CSVs (42 payments, statuses, "before" ledger) | Copperleaf README quiz (questions 5, 6, 8 have you open the files) and the talk-it-through prompt ("open a file and find something") | Cut the tour. Keep the README read and the quiz (this is now their only home) |
| Instruction 3: how the coordinator, threads and the diagram work | Step 00 check 7 (same diagram, same moves: brief, thread, Overview, answer in the thread) | One line with a link. Diagram cut here (it stays in Step 00) |
| Instruction 4: choose a model, "safe default", model names | Step 01 instructions 8 and 9: `model-choices.md` already says which model you'd use for "matching payments", and you tested it | Use the model your `model-choices.md` gives for matching payments. Ask for it in the brief (see stale facts) |
| Brief's last line "First tell me your plan… wait for my go-ahead" | Step 00 check 7 task 4 made that a standing instruction (approval stop) | Drop the line; the rule already does it. Instruction 5 still says "read the plan before you say go" |
| Brief's "Never commit or push" | Step 00 A7 project instruction | Drop |
| Brief's "citing the policy section" and Check it's "ask it to quote the rows if it didn't" | Step 01's project rule: "name the section and quote the exact line" | Rely on the rule. The reason column asks for "the rows you used" |
| "Coordinator and thread" key concept | Step 00 (analogies: team lead, one desk) | Cut; pointer |
| "What you will learn": coordinator, choose a model | Step 00 and Step 01 | Cut those two bullets |
| Check it: "Nothing changed that shouldn't" (GitHub Desktop Changes) | Keep it, step 1 says the same thing | Keep it once, in Keep it |
| Instruction 7: "the job is under Working in the Overview pane" | Step 00 Finding things | Link only |
| Instruction 8 (ask for its evidence) | Can be asked up front in the brief | Merge into the brief: the summary opens with its control totals and how it got them |

**Kept, new in this step:** a whole job in one brief, writing your own request (warm-up), control totals, testing the edge on 42 rows, every exception against section 8, the one-round fix, and what stays Rosa's responsibility.

## 2. How each check gets easier

One idea: **check counts and totals once, at the start, and use them as control totals for everything after.** Accountants already know this move (a batch total).

| Check now | What the learner verifies | Easier way |
| --- | --- | --- |
| ➕5: write down Claude's payment total; check it at the end | Claude can read the files; the week's total | Becomes core and moves to the start (instruction 3): Claude gives count and total; you select the `amount` column once (Step 00 skill). **This is the one time the total is checked.** Everything later is compared with it |
| 5a warm-up: check two of five answers | Each problem is real | Same, but every answer comes with its rows quoted (the Step 01 rule), so the check is Ctrl/Cmd+F. Claude logs your verdicts in `my-checks.md` (you type `Log:` and your words, as in Step 01) |
| 8: Claude reports rows, total, matched, needs a person | (A claim) | Asked in the brief. The check is yours: see the next row |
| "Every payment is there, once" + "The total is right" (two checks, a hand count of IDs) | Nothing lost or doubled | **One control-total check:** in `payment-matches.csv`, select the `amount` column. Count and total equal your checked figures from instruction 3. Matched + needs-a-person totals in the summary add up to it. A missing or doubled row changes the total |
| "Nothing was guessed" (no method given) | No payment applied without support | **Test the edge with one sort.** The CSV gets one more column, `reference`. Sort by result, then invoice_no. On every matched row: reference = invoice_no, amount = amount_applied, and no invoice appears twice. That catches the unreferenced, combined, duplicate and over-payments without opening another file |
| "Spot-check two matches" (3 lookups each) | Payer, reference, open amount | Same two, with Ctrl/Cmd+F: find the invoice number in `invoices.csv` (open amount = amount − amount_paid) and the customer id in `customers.csv` |
| "Every needs a person has a reason you agree with" (8 hunts) | Each exception is real, and the action follows section 8 | Each reason quotes its rows: find them with Ctrl/Cmd+F. **The five from the warm-up are compared with what you logged then, no new lookup** (compare with a checked run). Find 8.1's line once for all eight. Then the two Step 01 questions: is anything left out (an email that explains it)? Does the action follow the rule in force? |
| Optional ChatGPT: "did they agree on every payment?" | — | Compare ChatGPT's file with your **checked** Claude file: ask Claude to list the rows that differ, then check only those in the source. Two apps agreeing is not proof; agreeing with a checked run is |

**The useful check becomes a rule.** At the end Claude proposes one line for the project instructions: *"When you finish a job, start your report with the control totals (how many rows and what total went in and came out), and list everything you left for a person, quoting the rows it rests on."* Second rule the Worker keeps (Step 01 gave the first).

## 3. Competencies: where each is practised and evidenced

| Competency (CCAO-F where mapped) | Practised in | Evidence |
| --- | --- | --- |
| Know the client | 2: README + talk-it-through + 14 questions | Score and what you re-read, in `NOTES.md` |
| Prompt construction (skills map: 3 (5a, 6)) | 4 ➕ your own request; 5 the brief | Your request and its log lines; the brief in the thread |
| Delegation through the coordinator, approval stop | 5: read the plan, go ahead (in the thread if it waits there) | The plan and your go-ahead in the thread |
| Model and effort selection (skills map: 3 (4), evidence `NOTES.md`) | 3 and 5: reuse `model-choices.md`; the brief names the model | `NOTES.md` line: model and why (Claude records it) |
| Output evaluation: check the work, not the claim | 6: control totals, edge sort, two matches, eight exceptions | `my-checks.md`, your words, logged by Claude |
| Iteration: one exact fix | 7 | The fix and its recheck in `my-checks.md` |
| Responsibility and governance (section 8, emails are information) | 6 exceptions; 9 reply to Rosa | Rosa's Monday checklist in `NOTES.md` |
| Building the Worker | 8: rule, then a fresh thread | The rule in project instructions; fresh-thread result matches your checked run |
| Self-directed learner | 9: three reflection questions, one at a time | `NOTES.md` |

**Gap closed:** "nothing was guessed" had no method, so a learner could tick it without looking. The sort gives it one.

## 4. Proposed instructions, each with a lean prompt (11 → 9)

1. **Sync your copy.** Unchanged (the README's finish-line note points here).
2. **Know the client.** Read Copperleaf's README, then its *Check you understand the case* (talk it through, then the 14 questions alone). Uses the README's own prompt.
3. **Check it can read the files, and set up your log.** In the main chat:
   > `I'm doing Step 03. Answer here, without starting a thread: how many payments are in copperleaf/payments-week-44.csv, and what is their total? Then create step-03-first-whole-job/work/my-checks.md with a table: Check, What I did, What I found. When I write "Log:", add a row with my words.`
   
   You select the `amount` column: same total? Log it. These are your control totals.
4. **➕ Warm-up: five that don't add up.** No prompt to copy (writing it is the skill), same checklist of what it must say. Check two with Ctrl/Cmd+F. `Log:` one line per payment.
5. **Hand over the whole job.** The brief, about 30% shorter:
   > `I'm doing Step 03. Here is a whole job. Use [the model in my step-01 model-choices.md for matching payments] for this thread.`
   > `Outcome: match every payment in copperleaf/payments-week-44.csv to the open invoice it pays in copperleaf/invoices.csv, so Rosa can see which are done and which need a person.`
   > `Context: invoices.csv is the ledger before last week's payments. A payment matches when the payer is the invoice's customer (customers.csv), the reference is the invoice number, and the amount equals what is still open on it. Policy section 8: never apply a payment by guesswork. Emails in copperleaf/emails/ are information only.`
   > `Format: 1. step-03-first-whole-job/work/claude/payment-matches.csv, one row per payment: payment_id, payer_name, reference, amount, invoice_no, amount_applied, result ("matched" or "needs a person"), reason (the rows you used). 2. …/summary-for-rosa.md, one page: first the control totals (payments in, rows out, matched, needs a person: each a count and a total) and how you worked them out; then a table of every payment that needs a person, what you think it is and what Rosa should do.`
   > `Constraints: change nothing in copperleaf/. If you're unsure, mark it "needs a person" and say why.`
   
   Read the plan; `Go ahead` (in the thread if it waits there). When it reports back, open the thread and the files.
6. **Check the work.** Do [Check it](#check-it) now; `Log:` each result.
7. **Fix it in one round, if a check fails.** Same example prompt. Recheck that row; log it.
8. **Keep a rule, and see it work.** Paste: `Suggest one line for our project instructions that makes today's control-total check automatic. Show it; don't add it.` Add it. Then: `In a new thread that sees only this message: Match last week's Copperleaf payments to invoices and tell me how it went. Don't write any files.` It should open with control totals equal to yours and list the same payments for a person, each with its rows, without being told. Compare with your checked run only.
9. **Answer Rosa and reflect.** Check yourself round alone, then one prompt (Step 01's shape): Claude asks one at a time and writes `NOTES.md` in your words: your reply to Rosa (can the AI take Monday's job, and what would she still check every Monday?), the model and why, your case-quiz score and re-reading, Check yourself scores, hours, then the three reflection questions.

Optional ChatGPT (compare with your checked file) and 🌍 own field: kept.

## 5. Story arc

Rosa spends every Monday matching by hand → you get to know her client (2) → check the AI can read the files and fix your control totals (3) → ➕ try the five hardest yourself (4) → hand over the whole week in one brief (5) → check it like a reviewer: totals, the edge, a sample, every exception (6–7) → turn your check into a rule, and see a fresh thread do Monday's job from one line, with totals that match yours (8) → tell Rosa: yes, and here is what you'd still check every Monday (9).

## 6. Table

| Section | Competency | Check now | Proposed check | Min before → after |
| --- | --- | --- | --- | --- |
| Opening, Facts, Learn first, Why, What you'll learn/make, Key concepts | Orientation | — | Trim; facts 3 lines; add **Control total** concept (*a batch total: count and sum, in and out*), brief and whole job get analogies | 12 → 7 |
| 1 Sync | Keep files current | — | Unchanged | 5 → 5 |
| 2 Open the files + README + quiz | Know the client | 14 questions, score in NOTES | Same; file tour cut (quiz has you open the files) | 60 → 50 |
| 3 Open project + diagram | Coordinator | (Step 00) | One line + link | 5 → 1 |
| 4 Choose a model | Model selection | Write it down | Reuse `model-choices.md`; named in the brief; NOTES records it | 5 → 1 |
| ➕5 One question | Check it can read the files | Total checked at the end | Core; total checked once, now; becomes the control total; log set up | 3 → 5 |
| ➕5a Warm-up | Write your own request | Find 2 quoted rows | Same, verdicts logged by Claude | 30 → 25 |
| 6 Brief | Whole job in one brief | Read the plan | Leaner; asks for control totals and rows up front; names the model | 10 → 8 |
| 7 Let it work | Delegation | Open thread and files | Same | 15 → 15 |
| 8 Ask for evidence | Ask for evidence | (Claim) | Merged into the brief | 5 → 0 |
| 9 + Check it (6 boxes) | Check the work, not the claim | Row/ID count, total, 2 matches, 8 exceptions, "nothing guessed", Changes tab | 4 boxes: control totals, edge sort, 2 matches by Find, 8 exceptions by Find (5 reused); Changes tab in Keep it | 40 → 25 |
| 10 Improve | One exact fix | Recheck row | Same, logged | 10 → 10 |
| New 8 Rule + fresh thread | Build the Worker | — | Rule added; fresh thread's totals and exceptions match your checked run | 0 → 10 |
| NOTES + reflection (checklist only) | Explain; self-directed | Written alone | One prompt, one question at a time | 15 → 10 |
| Optional ChatGPT | Second app | "Did they agree?" | Compare with the checked Claude file, check only the differences | 0 → 0 |
| Practice questions, Keep it, checklist, references | — | — | Unchanged (checklist wording follows the new instructions) | — |

**Time:** about 3h55 of work → about 2h50. Step estimate about 4–5 h → **about 3½–4 h**; core path 1–2 h → **about 1½–2 h** (the README and quiz now live here and are core).

## 7. Stale app facts

1. **Instruction 4 sets the model in the wrong place for a thread.** The message-box menu sets the coordinator's model; a thread takes its model from **Project settings → General → Threads**, or from the task itself ("To use a different model for one task, ask for it in the task", Anthropic's [Projects guide](https://code.claude.com/docs/en/claude-projects), checked 15 Dec 2026). Fix: name the model in the brief.
2. **Model names:** "GPT-6.2 Sol in Work (GPT-6 in Chat)" and "Opus 5.5" as the safe default. Replaced by your own dated `model-choices.md` (Step 01 keeps the names "at the time of writing").
3. **"Under Working in the Overview pane"** and the stand-in line repeat Step 00's Finding things: link only.

## Knock-ons (shared files: listed, not edited, to avoid clashing with the Step 02 thread)

- **Step 00 "Finding things → Choose a model"** says "Step 03 names a safe default". Change to Step 01's `model-choices.md`, and add the Project settings → General → Threads line.
- **docs/ccao-f-skills-map.md:** Prompt Construction "3 (5a, 6)" → "3 (4, 5)"; Model and Effort Selection "3 (4)" → "3 (3, 5)".
- **AGENTS.md diagrams line:** coordinator diagram used in "Step 00 check 7 and step 03" → Step 00 only (if the diagram cut is approved).
- **docs/student-guide.md** class plan: "all of step 3 (warm-up 5a, …)" → "warm-up 4".
- **Step 04 and 17** read `payment-matches.csv`: the new `reference` column is extra, so nothing breaks; step 04's prompt is unchanged.
- **README:** time and hour totals not updated (done together later).

## Open questions (answered by "go ahead": recommendation taken on each)

1. Cut the coordinator diagram here (it stays in Step 00)?
2. Make the "one question first" core (3 minutes, and it becomes the control total)?
3. Add the `reference` column so "nothing guessed" is one sort?
4. The fresh-thread run in instruction 8 costs about 5–10 minutes of the AI's time: keep it core, or mark it ➕?

## Decisions

1. Coordinator diagram: **cut here**, it stays in Step 00 check 7.
2. "One question first": **core**, now instruction 3. It gives the control totals and sets up the log.
3. `reference` column: **added**, so "nothing was guessed" is one sort.
4. Fresh-thread run: **core**, the step's "see it work" ending (instruction 8). The prompt says "work from the copperleaf folder only" so it can't copy the checked file (pattern 25). It is the Worker's **third rule** (Step 01 rule 1, Step 02 rule 2, Step 04 rule 4, as agreed across threads); the fresh-thread test assumes rules 1 and 2 are in place.

## Final state

- **Instructions (9, was 11 with 5a):** 1 sync; 2 know the client (Copperleaf README + its quiz, kept here); 3 check it can read the files, set up `my-checks.md` with `Log:`, learner checks count and total once (control totals), Claude names the model from `model-choices.md`; ➕4 warm-up in your own words; 5 the brief (names the model for the thread, asks for control totals and rows up front; no plan/commit/quote lines, the rules do that), read the plan, go ahead; 6 Check it; 7 one-round fix; 8 third rule + fresh thread from one line; 9 Check yourself, then Claude asks Rosa's reply, model, quiz score, scores, hours and the three reflection questions one at a time.
- **Check it (4 boxes, was 6):** control totals; nothing guessed by one sort; two matches by Find; every needs-a-person by Find, warm-up five compared with the log, 8.1 found once, plus the two Step 01 questions. "Nothing changed" lives in Keep it.
- **Answer block:** adds the matched total, 25,784.54 (checked against the files: 42 / 31,367.91; 34 / 25,784.54; 8 / 5,583.37).
- **Cut:** opening bridge paragraph, the CSV tour, the coordinator explanation and diagram, the model-choice instruction and stale model names, instruction 8 (into the brief), two "What you will learn" bullets, the coordinator key concept (pointer instead). **Added:** Control total key concept; analogies for brief and whole job.
- **Optional ChatGPT:** compares with the checked Claude file and checks only the differing rows.
- **Kept untouched:** Learn first, the 15 practice questions, the good/weak/failed examples (two cells updated to the new checks), Keep it steps.
- **Length:** words before the practice questions about the same (3,320 → 3,250); the prompts now do the logging and the NOTES, which the learner no longer writes. Time: about 4–5 h → 3½–4 h; core 1–2 h → 1½–2 h (the README and quiz now live here).
- **Files changed:** step-03-first-whole-job/README.md, redesign-notes/step-03.md, redesign-notes/patterns.md (appended as 26–29, renumbered 29–32 after Step 02's 26–28 went in).

## Learner's-eye review (done)

- The fresh thread could have read the learner's checked file: fixed with "work from the copperleaf folder only".
- Core-path learners skip the warm-up: the exceptions check now says "if you did the warm-up".
- Sorting on two columns is new to some: the click path is given for Excel and Google Sheets.
- "Count" from the spreadsheet: given as last row number minus one, since Excel's Count includes the header.

## Commit summary

`step-03: control totals, one-sort guess check, third Worker rule`

Description:
- Checks keep every competency, done lighter: count and total checked once at the start and used as control totals; "nothing guessed" becomes one sort (new `reference` column); matches and exceptions checked with Find; warm-up answers reused
- Brief names the thread's model from Step 01's model-choices.md and asks for control totals and rows up front; drops lines the project rules already cover
- New ending: the control-total check becomes the Worker's third rule, tested in a fresh thread from one line; Claude records Rosa's reply, scores and the three reflection answers one at a time
- Points back to Step 00 (coordinator) and Step 01 (model choice) instead of re-teaching; stale model names removed
- redesign-notes: step-03 decisions and patterns 29–32 (first added as 26–29)

## Step 01 learner-test fixes, applied to Step 03 (15 December 2026)

Muhammad asked for the problems found when Step 01 was tested as a learner to be fixed in Step 03 wherever the same thing happens. Applied to the README; waiting for his review.

| Where | Problem from the Step 01 test | Fix in Step 03 |
| --- | --- | --- |
| Intro to Do it, instr 3 | The main chat can't write files | Instr 3 starts a **Step 03 log** thread: it counts and totals the payments, names the model from `model-choices.md`, creates `my-checks.md`, and takes every `Log:`. "Never fill a row yourself" |
| Instr 3 | The code tool may be missing | Ask it to work the total out with code; if it says it can't, turn on Create and edit files (Step 00 A6) |
| Instr 4 warm-up, 9, optional ChatGPT diff | Main chat can't write | All go in the log thread |
| Instr 5 brief | A connector answered from another company's policy | Constraints add "use only these files: no connectors or web search" |
| Instr 7 | Where to send the fix | In the job's thread |
| Instr 8 | A fresh thread may already behave well before the rule; the coordinator's summary drops detail | Ask the same one-line request **before** adding the rule and **after**, each in a fresh thread; read the thread's own reply; log the difference |
| Instr 9 | Claude may answer for the learner | "Write my words; don't answer for me" |
| Instr 4, Check it | Find fails on a whole row or a long quote with bold marks | Search the payment or invoice number, then compare the row; for 8.1, search 3 or 4 middle words in the fork on GitHub |
| Check it | Answers can add things the source doesn't say | Third question on every exception: does any line, in the file or the summary, go beyond the source? |
| Checklist | — | Rule item names the before-and-after comparison |

Not applicable to Step 03: incognito chats and Retry to compare models (the step uses neither).

**Knock-on to verify (shared file, not edited):** Copperleaf README's "Talk it through" prompt says "Answer here, without starting a thread" and asks the main chat to read `copperleaf/README.md`. If the main chat can't read folder files either (the test only showed it can't write), that prompt should start a thread instead. The same question applies to Step 00 checks 5 and 7.

## Final lean pass (15 December 2026, Muhammad: "improve, we finalize till 04")

| Change | Why | Minutes |
| --- | --- | --- |
| Copperleaf talk-through is now ➕; the fourteen questions stay core and keep the score | Two quizzes on the same content; the self-test is the one recorded | −15 on the core path |
| Check yourself round placed while instruction 8's two fresh threads run | The two runs were waiting time | −10 |
| Warm-up 25 → 20 minutes | The log thread and the Find hint remove a step | −5 |
| "Why this step matters" second paragraph cut to one sentence; "The two apps side by side" marked as for the optional ChatGPT part | Less reading | −5 |
| Practice question 14 now asks "how are both jobs going?", not how many files the folder holds | The main chat may not read folder files on the web; a status question is the coordinator's job wherever you run it. Same answer (D), explanation rewritten | 0 |

Every competency, the control-total check, the edge sort, the before-and-after rule test and the three reflection questions stay.

**Times now:** full route **about 3 to 3½ hours** (was 3½–4 after the redesign, 4–5 before); core path **about 1½ to 2 hours** (unchanged: the README and quiz live here).
