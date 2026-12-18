# Class 9: A brief, and checks agreed before the run

**Steps:** [Step 17](../../step-17-four-part-brief/README.md), [Step 18](../../step-18-review-contract/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** Rosa wants a brief that gives Ben the same result you get. Then, after a reminder went to a customer who had paid, she wants written checks agreed before the next run.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Every prompt you need today is below, copied from the steps; the step READMEs stay the reference for reading, home work and anything this page doesn't cover.

**Before class: read in the book** (at home, so class time goes on the job). Read the must-read lesson for each step; it is what today's work uses. Leave each chapter's *Check yourself* round until after class.

- **Step 17:** [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/), the one lesson to read first. If you have time, also: [Part II: Managing AI Workers](https://agentfactory.panaversity.org/managing-ai-workers/overview/), [5.2 Iterate: change the part that failed](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/), [5.3 Decompose complex requests](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/decompose/), [5.4 Run the brief in your own app](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/both-ai-vendors/).
- **Step 18:** [6.1 Agree the checks before you delegate](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/agree-the-checks/), the one lesson to read first. If you have time, also: [6.2 Run the four checks](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/), [6.3 Readers and the record](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/work-you-did-not-watch/), [6.4 Review the result in your own app](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/both-ai-vendors/).

**Have open.** Your Claude project, a spreadsheet app, GitHub Desktop.

**Files you'll use today:**

- `step-17-four-part-brief/work/my-checks.md`
- `step-16-architecture/work/role-contract.md`
- `step-17-four-part-brief/work/role-contract.md`
- `step-17-four-part-brief/work/iterations.md`
- `step-17-four-part-brief/work/brief.md`
- `step-17-four-part-brief/work/runs/claude`
- `step-18-review-contract/work/my-checks.md`
- `step-18-review-contract/work/review-contract.md`
- `step-18-review-contract/work/brief.md`
- `step-18-review-contract/work/run`

**What you'll make** (some of it is finished at home):

*Step 17: The Four-Part Brief*

- `work/brief.md`: the Four-Part Brief for the weekly receivables run, with each iteration recorded
- `work/runs/`: the staged run in Claude and a fresh-chat run of the same brief (optionally, ChatGPT's run too)
- `work/iterations.md`: each weak result, the part of the brief that caused it, and the change
- `work/role-contract.md`: version 4, pointing to the brief
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: how the two apps compared (if you did the optional ChatGPT part), and what Ben would need besides the brief
- the checker's report for each stage, in `work/runs/claude/`, unedited, with Claude's review beside it

*Step 18: The Review Contract*

- `work/review-contract.md`, committed **before** the run, so its date in your history comes first
- `work/run/`: the weekly run's results and its record
- `work/review.md`: the four checks, each finding, and the verdict
- `work/research-check.md`: the research report, each citation marked confirmed, wrong or not found, as in the book's [Lab 6, Task 12](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/lab/#task-12-the-terms-report)
- `work/role-contract.md`: version 5, with the review contract under Evaluations
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: what each check caught, and how the apps compared (if you did the optional ChatGPT part)
- `work/run/checker/`: the checker's reports, unedited, with Claude's review beside them

## The plan for the 3 hours

| Start | Do | Where | Done when |
| --- | --- | --- | --- |
| 0:00 | Concept talk: the Four-Part Brief and the review contract | — | — |
| 0:15 | Why the one line fails; the brief part by part; stages; run; fix the failed part; why it went generic; draft 4 | Step 17, instructions 1 to 7 and 9 | Each stage's totals match your earlier checks |
| 2:00 | Write the review contract, commit it, start the run | Step 18, instructions 1 to 4 | Committed before the run, which starts before you leave |
| 2:50 | Commit | Keep it | Pushed |

## Today, step by step

### Step 17: The Four-Part Brief

Today: instructions 1, 2, 3, 4, 5, 6, 7, 9, in this order. The [step itself](../../step-17-four-part-brief/README.md) has the reading, the full **Check it** list and everything for home.

> 🛠️ **Work with the [Panaversity AI Method](../../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold eight rules, so the prompts don't repeat them. A brief must still stand on its own, though: Ben, or another vendor's app, may run it without your project. Log every check as you go: type `Log:` in your Step 17 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 17 thread, its log, and bring the contract forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 17". In it, create step-17-four-part-brief/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy step-16-architecture/work/role-contract.md to step-17-four-part-brief/work/role-contract.md, unchanged.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. See why the one line fails.** Paste:

```text
Here is how Ben would brief the weekly run today: "Do the Monday receivables run. Everything's in the copperleaf folder." Without running it, list what a worker would have to guess, sorted into the four parts of a brief from chapter 5.1: outcome, context, format and constraints. Then list any steps Ben would add that are really method, not controls. Save it at the top of step-17-four-part-brief/work/iterations.md as "Before the brief".
```

**3. Write the brief, part by part.** Paste:

```text
Help me write step-17-four-part-brief/work/brief.md, a Four-Part Brief for Copperleaf's weekly receivables run, following chapter 5.1. Go one part at a time and wait for me after each:

1. Outcome: what exists when the run is done (the week's payments matched, the open invoices aged, and the reminders due drafted), ending with a "Done when" sentence someone else could test.
2. Context: who it is for (Rosa, and Ben when I'm away), and which source wins: customers.csv for credit limits (policy 3.2), the current policy for every rule, my corrections file from step 9 for confirmed allocations. Name the files that must NOT be used.
3. Format: the files the next readers need, with names and columns. Each stage's result opens with its control totals: how many rows, and their total.
4. Constraints: the content rules (amounts exactly as recorded, every rule cited by section, nothing guessed) and the autonomy (drafts only; anything outside the policy stops and is listed for a person).

Include a step only if it is a control the policy requires, and say which section, quoting its line. Keep it to one page.
```

Answer each part in your own words. Then check the controls: find each quoted policy line with Ctrl+F (Cmd+F on a Mac). A step whose line you can't find, or whose line is about how to do the work rather than what must be checked, is method: take it out. `Log:` what you kept and removed.

**4. Split it into stages.** Paste:

```text
Using chapter 5.3, add a "Stages" section to brief.md: stage 1, match the payments and list the ones that need a person; STOP for me to check them; stage 2, age the open invoices; stage 3, draft the reminders due. Say what is handed from one stage to the next, and where the stop is.
```

**5. Run it.** In your project's main chat, ask the coordinator for a fresh thread ([how](../../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)) and paste:

```text
Run step-17-four-part-brief/work/brief.md, stage 1 only, as of Monday 2 November 2026. Save the results in step-17-four-part-brief/work/runs/claude/. Then stop.
```

You have checked every one of these results before, so you don't work anything out again. For each stage, ask the thread to use the [work-checker skill](../../docs/work-checker.md) to run `compare` on the stage's result and your checked result named below, and save its report in `work/runs/claude/`. Look into each exception, and `Log:` each comparison:

- **Stage 1:** its control totals (payments in, matched, needing a person) with step 03's checked matches. Then the edge: the payments that need a person, line by line against step 03's. If one differs, is it a payment your step 09 corrections settled? That is the brief working, not an error.
- When stage 1 is right, reply `Go on to stages 2 and 3.` in that thread.
- **Stage 2:** its total open and overdue with your step 04 figures, or step 09's corrected figures if your corrections file settled a payment.
- **Stage 3:** its count and total with the reminder list you checked in step 05.

**6. Change the part that failed.** Look at every weak spot in the run: a missing column, a vague reason, a reminder without a section, a file it shouldn't have read, a result that didn't open with its control totals. For each, tell Claude in your Step 17 thread: what was weak, which of the four parts caused it (or whether it was the worker, not the brief), and the one change. Ask it to write your words in `iterations.md`, make only that change to `brief.md`, and run that stage again in a fresh thread. Stop when a run passes, or after three iterations.

**7. Find out why a prompt went generic.** In an ordinary chat (outside your project, see [Finding things in the apps](../../step-00-readiness-check/README.md#an-ordinary-chat-outside-the-project)), ask: `Write a reminder to a customer about an overdue invoice.` You will get something generic. Back in your Step 17 thread, say which parts of a brief were missing, and ask Claude to add your words to `iterations.md`. Then rewrite the request with the four parts, try it in the same ordinary chat, and `Log:` what changed.

**9. Draft 4 of the contract.** Paste:

```text
In step-17-four-part-brief/work/role-contract.md, add the weekly run's brief (work/brief.md) under Procedures, and a Change log line with today's date, approved by Rosa (pending): "Draft 4: weekly run brief, from step 17". Change nothing else.
```

### Step 18: The Review Contract

Today: instructions 1, 2, 3, 4, in this order. The [step itself](../../step-18-review-contract/README.md) has the reading, the full **Check it** list and everything for home.

> 🛠️ **Work with the [Panaversity AI Method](../../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold eight rules, so the prompts don't repeat them. Log every check as you go: type `Log:` in your Step 18 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 18 thread, its log, and bring the living documents forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 18". In it, create step-18-review-contract/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy step-17-four-part-brief/work/role-contract.md and step-17-four-part-brief/work/brief.md to step-18-review-contract/work/, unchanged.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. Write the review contract, before anything runs.** Paste:

```text
Help me write step-18-review-contract/work/review-contract.md for the weekly receivables run in work/brief.md, following chapter 6.1 of The AI Agent Factory. It is a table with four rows, and I'll answer each:
1. What must be checked: the facts, figures and decisions that make the run usable, including the policy rules it applies.
2. What evidence comes back: what the run returns so I can check it without redoing it (control totals at the top, a reason and a policy section on every row, a record of the files read).
3. What counts as success: tests the output must pass. Include: every payment appears exactly once; the totals match, to the cent, the figures I checked from the source files in steps 03 and 04; no reminder for any invoice that is paid, credited or disputed; every claim traces to a source.
4. What stops the worker: cases where it must stop and ask.
Then add "How deep to review", using the stakes. Don't run anything.
```

Answer each row in your own words. Rosa's ask (the reminder to a customer who had paid) must be caught by a success test.

**3. Commit it before the run.** In GitHub Desktop, commit `review-contract.md` on its own with the summary `step-18: review contract, before the run`, and push. This order is graded: a contract written after its run fails.

**4. Run the job.** In the main chat, ask the coordinator for a fresh thread ([how](../../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)) and paste:

```text
Run step-18-review-contract/work/brief.md, all stages, as of Monday 2 November 2026, stopping where it says. Save the results in step-18-review-contract/work/run/, with a record.md of every file you read and every step.
```

Approve the stop when stage 1's control totals match step 03's checked matches.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Each stage's totals match your earlier checks
- [ ] Committed before the run, which starts before you leave
- [ ] Step 17: the stop is real: stage 1 stopped before stage 2.
- [ ] Step 17: every step in the brief has its policy line, found by you.
- [ ] Step 18: `review-contract.md` is committed before anything in `work/run/`.
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** First ask the work-checker skill to check each step you worked on (`Use the work-checker skill to check my step NN before I commit.`); anything it lists that you finish at home is fine. Then review **Changes** in GitHub Desktop, make one commit for today's work, naming the steps in its summary, and push. Work you finish at home is committed when it is done.

## Home work after class 9

Do it in the **chat tab** of Claude Desktop, in your project, with the two skills you installed in Step 00. Each prompt below is exact: copy it as it is.

**1. Finish the work.** Step 17: instruction 10. Step 18: instructions 5 to 10 (read the record, the four checks, the verdict; the recompute uses the [work-checker skill](../work-checker.md)).

**2. The book's Check yourself round,** on your own in the book, with no AI. Write your score for each exam domain in the step's `NOTES.md`: [step 17](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/check-yourself/), [step 18](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/check-yourself/).

**3. Practice questions.** Each is shown one at a time; answer first, then Claude tells you if you were right, explains why, and answers your questions.

```text
Practice questions for class 9.
```

Want more? The book's own lesson quizzes for the same steps:

```text
Use the practice-questions skill for the book's questions for step 17.
Use the practice-questions skill for the book's questions for step 18.
```

**4. Your notes and reflection.** Fill in each step's `NOTES.md` (layout in [the notes template](../notes-template.md)), ending with your reflection: what you learned, what was hard and how you got past it, and what you will learn next on your own.

**5. Check each step before you commit it.** Run this for each step, fix what it lists, then commit and push in GitHub Desktop:

```text
Use the work-checker skill to check my step 17 before I commit.
Use the work-checker skill to check my step 18 before I commit.
```

**6. Read for the next class:** the must-read lessons listed under **Before class** on [class 10](class-10.md)'s page.
