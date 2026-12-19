# Step 04: One Job, Three Deliverables

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Turn one set of checked figures into the three things a business uses: a sheet, a one-page memo and five slides. You make them as Claude **artifacts**, improve them with Claude, save a copy of each in your folder, and teach your Worker to keep every figure straight.

> 🍃 **Copperleaf's ask:** Amira, Copperleaf's owner, asks every month how much customers owe and who is late. She wants one sheet she can sort, one page she can read, and slides she can show the bank.

> ⏱️ **About 3½ to 4 hours**, including the reading. Good places to pause: after instruction 3, after instruction 5, and after instruction 7. Your artifacts stay in Claude's **Artifacts** tab, and your log and files stay in your folder, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 1½ to 2 hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instructions marked ➕ (4a, 5a, 9 and 10), and do everything else. Read [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 3.** In class: instructions 1 to 6, and 7a (the fourth rule, which step 05 needs in the same class). At home: instructions 7 and 8, the must-read lesson, the Check yourself round, the practice questions and the Finish. Skip the ➕ instructions ([class 3 workspace](../docs/classes/class-03.md); [how the semester edition works](../docs/semester-edition.md)).

> 🎯 **The AI skill in this step:** turning one set of checked figures into a sheet, a doc and slides, each fit for its reader, and keeping all three true to the figures. Copperleaf is only the material.
>
> **Facts for this step**
>
> - The date is **Monday 2 November 2026**. **Days overdue** = 2 November minus the due date. The age bands are not yet due, 1 to 30, 31 to 60, 61 to 90 and over 90 days ([Receivables in five minutes](../copperleaf/README.md#receivables-in-five-minutes)).
> - Rosa has decided on the eight payments that needed a person in step 03: apply three, hold five. Her decisions are in [`start/rosas-decisions.md`](start/rosas-decisions.md). Read it once; you don't work them out.
> - A disputed invoice goes on its own line, never in the bands.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start. Each is short: read the part on Claude, and skim the rest.

- [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/): the pattern this step follows. Start here.
- [Where your work is saved](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/where-your-work-is-saved/): an artifact and the copies you save from it.
- [Sheets](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/sheets/), [Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/) and [Slides](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/slides/): how you and Claude edit each one. Read each just before its instruction.
- [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, at the end: your submission checklist asks for its scores.

[Build Something](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/overview/) gives the overview, and [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/), [Design](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/design/) and [Whiteboard](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/whiteboard/) go with the optional instructions 9 and 10.

## Why this step matters

Real work arrives in shapes: a sheet someone sorts, a page someone signs, slides someone presents. The skill is not "make slides". It is keeping one set of facts true in every shape: if the sheet says customers owe one amount and the slides say another, the bank stops trusting all of it. So you check the figures once, at the source, and compare every deliverable with them, never with each other.

An **aged receivables report** is one of the first things an owner, an auditor or a bank asks for, so it is worth getting exactly right.

## What you will learn

- How to ask for a sheet, a doc or a deck, and judge whether it suits its reader.
- How to keep three deliverables true to one set of checked figures.
- How to improve an artifact yourself and with Claude, and how an artifact differs from a copy saved from it.
- How to check who can open an artifact before anyone else sees it.

## What you will make

- Three artifacts in Claude's **Artifacts** tab: the sheet **Copperleaf aged receivables**, the doc **Overdue accounts memo** (one page to Amira) and the slides **Monday meeting** (five slides)
- A copy of each in `work/claude/`: `aged-receivables.xlsx`, `overdue-memo.docx` and `monday-slides.pptx`
- `work/claude/figures.csv`: the checked figures every later step uses
- `work/my-checks.md`: your log of every check and change. Claude writes the rows; you give the results
- `NOTES.md`, recorded by Claude as you answer, and one new line in your project instructions: figures come from the checked file
- Optional: `work/chatgpt/` and, on a paid plan, `work/dashboard-note.md`
- `work/checker-figures.md` and `work/checker-ages.md`: the work-checker skill's reports on your figures, unedited, with Claude's reviews beside them

## Key concepts

- **Aged receivables:** what customers owe, sorted by how late it is. *A queue of debts, oldest first.*
- **Age band:** a range of days overdue: not yet due, 1 to 30, 31 to 60, 61 to 90 and over 90. *Buckets sorted by lateness.*
- **Roll-forward:** what was open, minus what was paid, equals what is open now. *Opening balance to closing balance.*
- **Artifact:** a live sheet, doc or deck that you and Claude keep editing. It stays in your Claude account and starts private. *A live document on Claude's shelf.*
- **Copy:** a file saved or exported from an artifact, such as a Word or Excel file. *A photocopy: it never updates.*
- **Connector:** a link that lets the app read another service, such as Google Drive, instead of a file you upload. *A pipe to the live source.*

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief, then check and keep your work as **Check it** and **Keep it** say.

Do this step's work in one [thread](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name) called **Step 04**: a thread can reach the files on your computer, and the main chat can't. Your project instructions already cover plans, commits, the copperleaf folder and quoting sources, so the prompts don't repeat them. Log every check and change: type `Log:` and say what you did (several at once is fine); Claude adds the rows and asks you for the results.

> 🆓 **On the free route:** docs and slides work on every plan, but sheets need a paid plan. Make the book's free-plan version instead: in instruction 4, ask for a doc called "Aged receivables sheet" that holds only the two tables, and in instruction 7 save it as a Word copy, `work/claude/aged-receivables.docx`. Its totals are Claude's own arithmetic, not formulas, so check each band total against `checker-figures.md`. Without a project on your folder, download each copy and move it into `work/claude/` yourself (Step 00, A9).

**1. Start your Step 04 thread and its log.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 04". In it, create step-04-three-deliverables/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. Settle the figures first.** One set of figures, then three shapes. Paste:

```text
Step 04: settle the figures. Make no deliverables yet.
Start from copperleaf/invoices.csv (the ledger before last week's payments). Use only these files, no connectors or web search. Apply the payments marked "matched" in step-03-first-whole-job/work/claude/payment-matches.csv (with any correction in step-03-first-whole-job/work/my-checks.md) and the three Rosa approved in step-04-three-deliverables/start/rosas-decisions.md, exactly as she says. Leave every other payment unapplied.
Save step-04-three-deliverables/work/claude/figures.csv: every invoice still open on Monday 2 November 2026, with customer, invoice date, due date, amount open, days overdue (2 November minus the due date) and age band (not yet due, 1-30, 31-60, 61-90, over 90). Disputed invoices get their own line, not a band.
Then show me: open before the payments, minus applied, equals open now; applied plus unallocated; each band total; the disputed total; the five customers who owe most.
```

If it shows a plan first, check it matches the brief and reply `Go ahead`. If it says it can't run code or create files, see [Step 00, A6](../step-00-readiness-check/README.md#first-accounts-and-apps): exact figures for 40 rows need code, not mental arithmetic.

**3. Check the figures before anything else.** A mistake here would be copied into all three deliverables. In your Step 04 thread, paste:

```text
Use the work-checker skill on step-04-three-deliverables/work/claude/figures.csv: the total of amount_open by age_band, with duplicates checked on invoice_no, saved as step-04-three-deliverables/work/checker-figures.md; and the ages worked out again as of 2026-11-02, checking days_overdue and age_band, saved as step-04-three-deliverables/work/checker-ages.md. Write your review beside each. Don't edit the reports, and don't fix anything.
```

Then log each check:

1. **Open now.** `checker-figures.md`'s **Sum of `amount_open`** must equal Claude's "open now", with no duplicates, and its totals by `age_band` must equal Claude's band totals and disputed total.
2. **It ties to last week's cash.** Claude's applied plus unallocated must equal your control total of last week's payments from step 03 (`checker-payments.md`). Every payment is either applied or waiting. If they differ, ask the skill which payments the figures applied, and compare them with step 03's matches and Rosa's three decisions.
3. **The edges.** Press **Ctrl+F** (Windows) or **Command+F** (Mac) and find three invoices: **INV-4197** (Rosa's decision cleared it, so it isn't there), **INV-4247** (a part payment: what is left should match Rosa's file) and **INV-4199** (disputed, on its own line, not in a band).
4. **Every age, and the rule behind them.** `checker-ages.md` works out every invoice's days overdue and band again from its due date: any exception is a row to look into. Then ask:

   ```text
   In one line: how did you work out days overdue and the age band?
   ```

   Is it the rule your prompt gave? The checker shows the rows agree; the rule tells you they will agree next month too.

When all four pass, type `Log: checked figures: the open total, each band total, the overdue total (1 to 90 days) and the disputed total, from your report`. Every deliverable is compared with this row.

**4. Make the sheet.** Paste:

```text
Using only step-04-three-deliverables/work/claude/figures.csv, make a sheet called "Copperleaf aged receivables" with two tabs:
1. "Invoices": every row, with a filter on the header row, sorted by days overdue, oldest first.
2. "Summary": the total in each age band and the disputed total, using formulas that add up the Invoices tab (not typed numbers), then one row per customer with its total and its oldest days overdue.
Tell me which cell holds the grand total. Don't save a file yet.
```

Click the grand total: it should show a formula, not a typed number. Harbourline paid nothing last week (try Ctrl/Cmd+F in `copperleaf/payments-week-44.csv`), so its total on the Summary tab should equal the C001 total you checked in Step 00. Read it as Amira would: can she sort it by customer and by days overdue? If not, ask for it. Log what you found.

**➕ 4a. Work in the sheet yourself (about 7 minutes).** A sheet is live too ([Sheets](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/sheets/)). On the free route, skip this.

1. **Ask Claude about some cells.** On the Summary tab, select one band total and ask Claude which rows of the Invoices tab it adds up. Check the answer against the formula you see.
2. **Type in it yourself,** for a small fix, such as a clearer column heading.
3. **Look at the version history.** Open **Version history** and see the versions Claude and you made. Don't restore one: restoring an old version also removes every edit made after it.

Log what you did.

**5. Make the memo.** Paste:

```text
Using only figures.csv and copperleaf/policies/credit-and-collections-policy.md, write a one-page doc to Amira called "Overdue accounts memo". Cover the total owed, how much is overdue, and each account with an invoice more than 30 days overdue: what sections 4 and 5 call for now. Put the decisions that need Rosa or Amira in a short list at the top. Recommend nothing the policy doesn't support. End with a Sources list: each policy claim with its section and exact line. Don't save a file yet.
```

Check two things, and log each:

1. **Its figures.** The total owed and the overdue total are exactly your checked figures.
2. **Its policy claims.** Take the Sources list. Open the policy in your fork on GitHub and find each section 5 line with Ctrl/Cmd+F: search 3 or 4 words from the middle of the line, because bold marks can block a longer search. (You checked 4.1 in step 01, so just see it's the same line.) Then ask of each: is it the rule in force, not an older one? Does the memo say everything the line says, for every account it applies to? And does any line of the memo go beyond the policy, such as a promise or a payment plan the policy doesn't give? If so, tell Claude what to fix, and check again.

**➕ 5a. Improve the memo for its reader (about 15 minutes).** A doc is live: you and Claude both work on it. Read it as Amira would: can she find the decisions and the key figure in a minute? Then improve it once in each of the book's four ways ([Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/)):

1. **Type** a small fix yourself, such as a heading.
2. **Select some words and click Ask Claude** (Anthropic calls it Edit with Claude) to change only those words, for example to shorten one paragraph.
3. **Select some words and click Comment.** Keep **@Claude** in the box, write the change, for example `make it clear who decides this hold`, and send it with **Send to Claude** ticked. Claude makes it and says why.
4. **Ask in the chat** for the biggest change your reading found, ending `Keep every figure as in figures.csv, and tell me what you changed.`

After each change, glance at the total owed and the overdue total, and log it, for example `Log: memo, comment: asked who decides the hold; Claude named Rosa; figures unchanged`. Grading work in rounds, with a second AI's review, is the [Dr. Gilsdorf method](../step-06-second-opinion/README.md#the-dr-gilsdorf-method), which you learn in step 06.

**6. Make the slides.** Paste:

```text
Turn the Overdue accounts memo into five slides for Amira's Monday meeting, called "Monday meeting": 1) title and report date, 2) total owed and how much is overdue, 3) a bar chart of the age bands, with each amount on its bar, 4) the five largest balances, 5) what needs a decision this week. Every number comes from figures.csv, exactly, never rounded. Put the source file and date in a small footer on slides 2 to 5. Don't save a file yet.
```

Read it as the bank would: one point a slide, nothing that needs explaining. Change it once in each of the book's three ways ([Slides](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/slides/)), logging each: **type** a small fix yourself (a shorter title), click **Comment**, click a slide and write a change with **Send to Claude** ticked, and **ask in the chat** for the biggest change your reading found, ending `Keep every figure as in figures.csv, and tell me what you changed.`

Then check every figure on slides 2 to 4 against your checked figures: the same, and not rounded (36,878.25, never "36.9k": a rounded number can hide a mistake). Does slide 5 ask for any decision the memo doesn't support? Log it. Present the deck as Amira would see it: click **Present**, press **F** for full screen, and use the arrow keys. Press **Escape** to end.

**7. Check who can open them, then save a copy of each.** A new artifact is private. Open **Share** on each of the three and confirm only you can open it (on the Free plan, Share may offer less, or nothing). Don't share them: nothing goes out before the checks are done and the right person has signed. And open artifacts others share with you only if you trust them: a page can hide instructions that try to trick an AI.

A copy doesn't change when its artifact does, so save copies only now, when all three are final. Paste:

```text
Save a copy of each artifact in step-04-three-deliverables/work/claude/: the "Copperleaf aged receivables" sheet as aged-receivables.xlsx, the "Overdue accounts memo" doc as overdue-memo.docx and the "Monday meeting" slides as monday-slides.pptx. Don't change the artifacts.
```

If saving fails, export each one yourself (the arrow beside its name, then **Export**) into `work/claude/`. Open each copy and find the total owed: it should be your checked figure.

See that a copy is only a copy: type one word into the memo artifact, and it doesn't appear in `overdue-memo.docx`. Delete the word again. If you change an artifact later, save its copy again. Log it.

**7a. Keep a rule, and see it work.** Paste in your Step 04 thread:

```text
Suggest one line for our project instructions that makes this step's main check automatic, such as "Take every figure for a deliverable from the checked figures file, exactly as written, and name that file on it." Show it; don't add it yourself.
```

Don't add it yet. First see what your Worker does without it. In your project's main chat, send:

```text
In a new thread that sees only this message: Amira wants one slide for the bank on what customers owe Copperleaf as of 2 November 2026, and whether any account goes on hold. Use only the files in this folder, no connectors or web search.
```

Open that [thread](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name) and read its own reply and slide, not the main chat's summary. Compare it with your checked figures: which file did it use, are the total owed and overdue total yours, are they rounded, and is the file named on the slide? Log what you see.

Now add the line to your project instructions ([Step 00, A7](../step-00-readiness-check/README.md#then-your-claude-project)). It is your Worker's fourth rule. Send the same message again, open the new thread, and compare in the same way: your checked figures, unrounded, `figures.csv` named on the slide, and the hold answered with section 4.1 quoted (your first rule). If the second slide is no better than the first, tighten the line and try once more. Log the before and after. Amira's Monday pack is ready, and your Worker now keeps the figures straight without being told.

**8. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-04-three-deliverables/NOTES.md, in the layout of docs/notes-template.md. Write the three artifacts' names and where their copies are. Then ask me one at a time, push back once on a vague answer, and write my words:
1. Which reader each deliverable is for, and one thing I changed to suit them. Ask me; don't answer for me.
2. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
3. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
4. What I learned.
5. What was hard, and how I got past it.
6. What I'll learn next on my own.
```

**➕ 9. Optional, on a paid plan: a dashboard through a connector.** Put your checked `figures.csv` (not `copperleaf/invoices.csv`, which is from before last week's payments) in your own Google Drive and open it as a Google Sheet. Connect Google Drive in Claude, and Google Sheets if listed separately ([Skills and connectors](../step-00-readiness-check/README.md#skills-and-connectors)). Ask for the age bands and the five largest balances as a Claude Data dashboard that reads from that sheet. Check it as the book's [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/) page says: open the query behind the total owed, answer three questions (what is counted, which dates, what is left out), and check the total is your checked figure. In `work/dashboard-note.md`, write what the query showed, when a connector beats an upload (data that changes every week) and when it doesn't (a one-off job, or data that must not leave your computer).

**➕ 10. Optional: one more kind of artifact.** The book shows three more forms: [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/), [Design](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/design/) and [Whiteboard](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/whiteboard/). Try one with the same figures, for example a whiteboard that plans Monday's chase-up calls (paid plan), or a one-page printable handout of the age bands. In `NOTES.md`, write which reader it would suit better than the sheet, the doc or the slides, and why.

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `copperleaf/invoices.csv`, `copperleaf/policies/credit-and-collections-policy.md`, `start/rosas-decisions.md` and your checked `step-03-first-whole-job/work/claude/payment-matches.csv` (or your `work/chatgpt/` copy, if you work only in ChatGPT).
2. Paste the prompts from instructions 2, 4, 5 and 6 in turn, changing `work/claude/` to `work/chatgpt/` and asking for each one as a file to download. (ChatGPT's own pages and slides live in **Space**, on Pro, Business and Enterprise plans; a file to download works on every plan.)
3. Download the files into `work/chatgpt/`, open each one, and compare its figures with your checked figures from Claude's run (instruction 3). You check against the source once; the second run is compared with the checked one.
4. In `NOTES.md`, compare: did both apps get the same band totals? Which made the better sheet, memo and slides for their readers, and why? Where did each app keep the files before you downloaded them?

> 💡 Working only in ChatGPT? Later steps read files you made here, such as `step-04-three-deliverables/work/claude/figures.csv`. Wherever a step names a file in a `work/claude/` folder, use your copy in the matching `work/chatgpt/` folder instead (and the other way round if you work only in Claude). Do instruction 3's checks on your own run.

## Check it

You logged these as you went, so this is one read of `work/my-checks.md`. Every row has your result in your words.

- [ ] **The figures tie out.** Open now and each band total equal the work-checker skill's totals in `checker-figures.md`, and applied plus unallocated equals your step 03 control total of last week's payments.
- [ ] **The edges are right.** INV-4197 isn't open, INV-4247 shows only what Rosa's file leaves open, and INV-4199 is on its own line, not in a band.
- [ ] **Every age, and the rule behind them.** `checker-ages.md` has no exception you haven't looked into, and Claude's one-line rule is the one your prompt gave.
- [ ] **The sheet uses formulas.** The grand total shows a formula, and Harbourline's total equals your Step 00 C001 total. (On the free route, each band total matches `checker-figures.md`.)
- [ ] **Each deliverable matches the checked figures,** not each other: the memo's and the slides' total owed and overdue total are your checked figures, with nothing rounded.
- [ ] **The memo's policy claims hold.** You found each section 5 line, each is the rule in force, and the memo leaves out nothing the lines say and adds nothing they don't.
- [ ] **All three are still private,** and **the copies match**: each copy shows the checked total owed, and the memo copy has your changes.
- [ ] **The rule works.** Your project instructions have the fourth rule, and your log compares the fresh thread's slide before and after it: after, it used your checked figures, unrounded, with the file named.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

With Rosa's three decisions applied and the other five payments held, so that **2,413.22** is unallocated, your figures as of 2 November 2026 should be:

| Band | Amount |
| --- | --- |
| Not yet due | 18,028.55 |
| 1 to 30 days | 12,441.91 |
| 31 to 60 days | 3,908.97 |
| 61 to 90 days | 1,414.76 |
| Over 90 days | 0.00 |
| Disputed (INV-4199, on its own line) | 1,084.06 |
| **Total still open** | **36,878.25** |

The overdue total (1 to 90 days) is **17,765.64**. The roll-forward: **65,832.94** open before the payments, minus **28,954.69** applied, equals **36,878.25**; and 28,954.69 applied plus 2,413.22 unallocated equals **31,367.91**, last week's payments. If your total is **40,048.40**, the run applied only the exact matches and left out Rosa's decisions; if it is 36,382.79, it applied Riverside's payment, which nobody has confirmed yet.

The oldest invoice is INV-4141 (Harbourline), **72** days overdue, in the 61 to 90 band. Harbourline's total is **10,211.79**, as in Step 00. Because INV-4141 is more than 60 days overdue, section 4.1 puts Harbourline on hold, and because its limit (25,000) is above 10,000, section 4.3 says the Owner is told the same day. A memo that leaves that out has left out part of the rule.

</details>

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Seventeen short work scenarios, written like the exam's: each says how many answers to choose. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 04 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all seventeen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 04.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 04.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A sales director wants the quarter's pipeline as something she can sort and filter, plus a one-page note for the board. Which pair of deliverables fits each reader? *Choose one.*

- **A.** A sorted table in a long chat reply, which both readers can copy from
- **B.** One slide deck for both, with the detailed figures in an appendix
- **C.** A spreadsheet for the director and a short document for the board
- **D.** A document for the director and a spreadsheet the board can filter

**2.** Claude builds an aged receivables sheet and a memo from it. The memo says 12,400 is over 90 days overdue; the sheet's over-90 column totals 11,900. What should the reviewer do? *Choose one.*

- **A.** Trust the memo: it was written after the sheet was checked
- **B.** Change the sheet's column to 12,400, so the memo and the sheet agree
- **C.** Ask Claude which figure is right and fix the other one to match
- **D.** Recompute the over-90 total from the invoices; fix the wrong one

**3.** An accountant saved a Word copy of a doc artifact for the auditor, then fixed a wrong total in the artifact. What is true of the Word copy? *Choose one.*

- **A.** It updated with the artifact, since both are kept in her Claude account
- **B.** It still shows the old total, so she saves a new copy and replaces it
- **C.** It updates the next time the auditor opens it from the shared folder
- **D.** It now shows both totals, with the fix marked as a tracked change

**4.** A team wants Claude to answer questions from sales figures that live in a shared Google Drive folder and change daily. What is the better approach? *Choose one.*

- **A.** Connect the Drive folder, so Claude reads the current files each time
- **B.** Upload the files to a project once, so every chat can read them
- **C.** Download the files and upload them to each new chat every morning
- **D.** Save the key figures to memory and update them at the end of each week

**5.** A finance team wants an aged-debt report its CFO can filter and its board can skim. Which request asks for the right deliverables? *Choose one.*

- **A.** "Write a full aged-debt report that suits both the CFO and the board."
- **B.** "Make a sheet with age bands for the CFO and a one-page memo for the board."
- **C.** "Make a slide deck on aged debt, with detail slides the CFO can study closely."
- **D.** "Summarise aged debt in chat, with a table the CFO can copy into a spreadsheet."

**6.** Claude's five-slide deck repeats the memo word for word. The audience is a busy board. What should change? *Choose one.*

- **A.** Switch to a cleaner template so the slides look less like the memo
- **B.** Add more slides, so each paragraph of the memo gets its own slide and space
- **C.** Brief the slides for the board: one point each, figures matching the sheet
- **D.** Remove the figures from the slides so the board can focus on the main message

**7.** An analyst asks Claude to compute days overdue for 300 invoices. What makes the result trustworthy? *Choose one.*

- **A.** Claude computes them with code in a sheet, and she spot-checks a few
- **B.** Claude works them out in its reply and lists the dates for each invoice
- **C.** She trusts the totals row: the sheet's formulas were built by Claude
- **D.** She asks Claude to check its answers twice and review where they differ

**8.** A memo built from a sheet says the total overdue is 18,000; the sheet says 17,800. Which TWO steps are right? *Choose two.*

- **A.** Recompute the total from the source data
- **B.** Ask Claude which of the two figures is correct
- **C.** Change the memo to 17,800 to match the sheet
- **D.** Fix whichever is wrong, then check the other figures they share

**9.** A user wants Claude to read figures from a spreadsheet that updates hourly in her company's drive, without uploading it each time. What does she need? *Choose one.*

- **A.** A bigger context window, so the whole sheet fits in one chat
- **B.** A connector to that drive, so Claude reads the current file
- **C.** Memory turned on, so Claude keeps the figures between chats
- **D.** A project with the sheet uploaded once as project knowledge

**10.** A memo for the board is ready. Which question best tests whether it is fit for its reader? *Choose one.*

- **A.** Does it include every figure from the sheet, so nothing is left out?
- **B.** Does it follow the company's memo template and house style?
- **C.** Is it at least two pages, so the board sees the full analysis?
- **D.** Can a board member find the decision and key figure in a minute?

**11.** A school office wants a printable one-page notice for parents, in the school's own colors and fonts. Which approach fits best? *Choose one.*

- **A.** A whiteboard, so the office staff can group their ideas before deciding anything
- **B.** A spreadsheet with the notice text in its cells and the school colors applied
- **C.** A long chat answer that describes the layout, for a designer to build later on
- **D.** Claude Design, using the saved brand, then a check at real size of every word

**12.** A team has an approved poster in Claude Design and wants to try a very different layout. What should it do first? *Choose one.*

- **A.** Nothing: Design keeps every earlier version, so the team can restore one later
- **B.** Export a PDF copy, because Design doesn't keep old versions of a design yet
- **C.** Leave a comment on the canvas with Send to Claude unticked, as a saved marker
- **D.** Ask Claude to remember the approved layout in memory before it changes it

**13.** A team is choosing between three ways to run a new returns process and has only rough notes. Which tool fits this stage? *Choose one.*

- **A.** A slide deck for the managers, so the decision can be presented right away
- **B.** A spreadsheet that totals the cost of each option from the team's estimates
- **C.** A whiteboard, to group the ideas, order the steps and show what depends on what
- **D.** A printable one-page design that shows the chosen option to every member of staff

**14.** A team asks Claude what is missing from its whiteboard, and Claude adds six new risks. What should the team do next? *Choose one.*

- **A.** Decide for each of Claude's ideas whether to keep, change or remove it
- **B.** Keep all six of them, since Claude adds ideas to the board only when asked
- **C.** Delete the board and start the plan again from scratch in a doc
- **D.** Ask Claude to label its own ideas as reviewed, then carry on

**15.** An analyst asks Claude for a spreadsheet, but it answers only with text in the chat. Which setting should she check first? *Choose one.*

- **A.** That memory is turned on, so Claude remembers it can make files for her
- **B.** That the chat isn't incognito, since incognito chats can't produce files
- **C.** That Create and edit files is turned on in Settings, under Capabilities
- **D.** That Research is turned on, so Claude can look up how to build a sheet

**16.** An analyst's doc artifact has one wrong sentence in a long section. She wants only those words changed, and the rest left exactly as it is. Which way fits best? *Choose one.*

- **A.** Ask Claude in the chat to rewrite the section with the sentence corrected
- **B.** Select the sentence, click Ask Claude, and type the change she wants
- **C.** Export the doc to Word, fix the sentence there, and upload it again
- **D.** Ask Claude for a new version of the whole doc with the sentence put right

**17.** A manager wants the board to read a Claude doc before Friday, but not change it. What should she check before sending anyone the link? *Choose one.*

- **A.** That the doc is exported as a PDF first, since any shared link allows editing
- **B.** Nothing: a doc artifact is shared with the whole company when it is made
- **C.** That each board member has signed in to Claude once, so the doc appears
- **D.** What her Share button offers, and that board members get Viewer, not Editor

### Answers

<details>
<summary>Open the answers only after you have answered all seventeen</summary>

**1. C.** Pick the form the next reader uses: a sheet for someone who sorts and filters, a document for a board that reads a note. One form for both (A, B) or the forms swapped (D) ignores the readers. *Domain 2: Output Evaluation and Quality Control. Read:* [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)

**2. D.** When two outputs disagree, go back to the source and recompute, then fix the one that's wrong. Trusting the later one (A), forcing a match (B) or asking the AI (C) guesses instead of checking. *Domain 2: Output Evaluation and Quality Control. Read:* [Sheets](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/sheets/)

**3. B.** A file saved from an artifact is only a copy: it doesn't change when the artifact does, so after any change you save a new copy. A and C treat the copy as live, and D describes something a copy doesn't do. *Domain 5: Configuration and Knowledge Management. Read:* [Where your work is saved](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/where-your-work-is-saved/)

**4. A.** A connector lets Claude read the live source instead of a copy. A one-time upload (B) goes stale as the figures change, daily uploads (C) are slow and drift, and memory (D) isn't for data. *Domain 3: Capability, Model, and Context Selection. Read:* [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/)

**5. B.** Name each deliverable for its reader. One report for both (A), slides (C) or a chat table (D) fit neither a CFO who filters nor a board that skims. *Domain 1: Task Definition and Prompting. Read:* [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)

**6. C.** Brief the output for its reader and keep the figures consistent with the source. A template (A) changes looks, more slides (B) keep the copying, and dropping the figures (D) removes what the board needs. *Domain 1: Task Definition and Prompting. Read:* [Slides](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/slides/)

**7. A.** Use code for exact figures and spot-check against the source. Working in a reply (B) is estimation, and an unchecked totals row (C) or Claude checking itself twice (D) is no evidence. *Domain 3: Capability, Model, and Context Selection. Read:* [Sheets](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/sheets/)

**8. A, D.** Recompute and fix, then compare the other facts the outputs share. Asking the AI (B) isn't a check, and matching the memo to the sheet (C) assumes the sheet is right. *Domain 2: Output Evaluation and Quality Control. Read:* [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)

**9. B.** A connector lets Claude read the live source. A context window (A) and memory (C) don't reach the drive, and a one-time upload (D) is stale within the hour. *Domain 3: Capability, Model, and Context Selection. Read:* [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/)

**10. D.** Fit for purpose means the reader can use it. Every figure (A) or a longer memo (C) buries the point, and a template (B) is form, not fitness. *Domain 2: Output Evaluation and Quality Control. Read:* [Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/)

**11. D.** Claude Design makes things people look at, such as posters and handouts, and uses a saved design system for the brand; you still check it at real size and read every word. A whiteboard (A) is for thinking before the answer is known, a sheet (B) is for figures, and a description (C) isn't the notice. *Domain 3: Capability, Model, and Context Selection. Read:* [Design](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/design/)

**12. B.** Design does not keep old versions yet, so save a PDF before a big change; to go back, you redo the changes. You can also tell Claude "Save what we have and try a completely different approach", and it saves the current design and says where. A (version history) is wrong, a comment (C) saves nothing of the layout, and memory (D) is not a copy of the design. *Domain 4: Workflow Design and Integration. Read:* [Design](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/design/)

**13. C.** A whiteboard is for thinking before the final answer is known: grouping ideas, ordering steps and drawing dependencies. When the plan is clear, turn the board into a doc or a deck. Slides (A) and a design (D) present an answer not yet reached, and a sheet (B) handles figures, not the options' shape. *Domain 3: Capability, Model, and Context Selection. Read:* [Whiteboard](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/whiteboard/)

**14. A.** On the board, Claude's ideas look just like the team's, so a person decides on each one. Keeping them all (B) trusts them unchecked, starting over (C) loses the team's work, and Claude labelling its own ideas (D) is not a review. *Domain 2: Output Evaluation and Quality Control. Read:* [Whiteboard](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/whiteboard/)

**15. C.** Making files and artifacts needs Create and edit files turned on under Settings, Capabilities (on Team and Enterprise plans, an owner turns it on). Memory (A), incognito (B) and Research (D) don't decide whether Claude can create a file. *Domain 3: Capability, Model, and Context Selection. Read:* [Build Something](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/overview/)

**16. B.** Selecting words and using Ask Claude changes only those words. Asking in the chat (A) or for a new version (D) invites changes elsewhere, and a Word round trip (C) leaves a copy that no longer matches the artifact. Typing the fix herself would also work for one sentence. *Domain 4: Workflow Design and Integration. Read:* [Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/)

**17. D.** An artifact starts private, and the owner chooses who sees it and at what level: a Viewer can read, an Editor can also change it. So check what Share offers on her plan and give Viewer. Links don't always allow editing (A), docs aren't shared automatically (B), and an account alone (C) doesn't set the access level. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/#share-it-and-save-a-copy)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 04 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-04: three deliverables` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/claude/` with `figures.csv` and a copy of each artifact: `aged-receivables.xlsx` (`aged-receivables.docx` on the free route), `overdue-memo.docx` and `monday-slides.pptx`
- [ ] Optional: `work/chatgpt/` with ChatGPT's files
- [ ] `work/my-checks.md`: every check and every change, with your result on each
- [ ] **Checked:** the figures tied to your own column sum and your step 03 total, the edges and one age checked by you, and each deliverable compared with the checked figures
- [ ] Your project instructions have the fourth rule: figures come from the checked file, exactly, with the file named
- [ ] `NOTES.md`: the name of each artifact and where its copy is, which reader each suits, and how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] Optional: `work/dashboard-note.md`
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

> 🎉 **Your first win.** When steps 1 to 4 have passed, about 14½ to 16½ hours in, Step 00 included, you have done something most people who use AI never do: you handed an AI a whole job, checked what came back against its sources instead of trusting it, and turned one set of checked figures into a sheet, a memo and slides for real readers. That skill is useful at work tomorrow, in any job. It is not a level or a certificate, just a good moment to notice how far you have come, and to tell someone. The first finish line, AI Work Practitioner, is at step 12 ([Three finish lines](../README.md#milestones-and-pacing)).

## References

- [Build Something](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/overview/) and [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)
- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) (Anthropic): how Claude makes sheets, documents and slides
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 4 and 5

---

[← Step 03: Your First Whole Job](../step-03-first-whole-job/) · [Roadmap](../README.md#roadmap) · [Step 05: Behind the Screen: A Safe Desk for the Work →](../step-05-behind-the-screen/)
