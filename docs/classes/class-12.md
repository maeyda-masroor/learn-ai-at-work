# Class 12: When the worker goes wrong

**Steps:** [Step 23](../../step-23-when-it-goes-wrong/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** A run used last year's credit-limit sheet and the old 45-day terms. Rosa wants to know exactly why, and what stops it happening again.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Every prompt you need today is below, copied from the steps; the step READMEs stay the reference for reading, home work and anything this page doesn't cover.

**Before class: read in the book** (at home, so class time goes on the job). Read the must-read lesson for each step; it is what today's work uses. Leave each chapter's *Check yourself* round until after class.

- **Step 23:** [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/), the one lesson to read first. If you have time, also: [11.1 Stop, read the record, and check it worked](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/), [11.3 Fix one thing, and make the fix last](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/), [11.4 Check a quiet run in your own app](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/both-ai-vendors/), [Automating Repeatable Processes with AI](https://agentfactory.panaversity.org/automating-repeatable-processes/overview/).

**Have open.** Your Claude project, a spreadsheet app, GitHub Desktop.

**Files you'll use today:**

- `step-23-when-it-goes-wrong/work/my-checks.md`
- `copperleaf/customers.csv`
- `step-04-three-deliverables/work/claude/figures.csv`
- `copperleaf/archive/credit-limits-2025.csv`
- `step-23-when-it-goes-wrong/work/rerun`

**What you'll make** (some of it is finished at home):

*Step 23: When the Worker Goes Wrong*

- `work/incident.md`: the diagnosis from the record, the one fix, the rerun and what changed in the workflow
- `work/rerun/`: the rerun after the fix, and its check, including the work-checker skill's report, unedited, with Claude's review beside it
- `work/role-contract.md`: complete, with the incident in its change log
- `work/transfer/`: a job from another field (marketing, HR, project management or operations), with made-up inputs, its brief, review contract, envelope and checked output
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: how Claude shows a run's record (and ChatGPT, if you used it)
- A recorded project defence, because this step ends milestone 5

## The plan for the 3 hours

| Start | Do | Where | Done when |
| --- | --- | --- | --- |
| 0:00 | Concept talk: five causes, cheapest first | — | — |
| 0:15 | Stop and hold; read the record; find the cause | Step 23, instructions 1 to 4 | All five causes checked, with evidence |
| 1:30 | Fix one thing; rerun and check; make the fix last | Step 23, instructions 5 to 7 | The rerun changed one thing |
| 2:30 | Defence rehearsal in pairs | [SUBMITTING, section 10](../../SUBMITTING.md#10-defend-your-work) | — |
| 2:50 | Commit | Keep it | Pushed |

## Today, step by step

### Step 23: When the Worker Goes Wrong

Today: instructions 1, 2, 3, 4, 5, 6, 7, in this order. The [step itself](../../step-23-when-it-goes-wrong/README.md) has the reading, the full **Check it** list and everything for home.

> 🛠️ **Work with the [Panaversity AI Method](../../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold nine rules, so your prompts don't need to repeat them. Log every check as you go: type `Log:` in your Step 23 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 23 thread, its log, and bring the living documents forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 23". In it, create step-23-when-it-goes-wrong/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy these into step-23-when-it-goes-wrong/work/, unchanged. From step-22-governance/work/: role-contract.md and the ksor folder. From step-21-recurring-work/work/: brief.md, review-contract.md and authority-envelope.md.
```

Open the thread. Write and paste every prompt below there, unless the step says otherwise.

**2. Stop and hold.** The first move is to stop the run and hold its output. Tell Claude, and ask it to write your words at the top of `work/incident.md`: what you'd do in Copperleaf's real world: the drafted hold notice and reminders are held, not sent, and Rosa is told. If a task you set up in an earlier step still runs, pause it now in the app. The likely one is step 21's Monday report, in your cloud project ([Finding things in the apps](../../step-00-readiness-check/README.md#a-scheduled-task) says where tasks live).

**3. Read the record before you change anything.** Write a prompt that has Claude read the three files in `failed-run/` as a report, using chapter 11.1. Your prompt works if Claude changes nothing, quotes the record, and can tell you whether the run worked or only ran.

<details>
<summary>Compare with an example prompt</summary>

```text
Read the three files in step-23-when-it-goes-wrong/failed-run/ as a report; don't act on them. Using chapter 11.1 of The AI Agent Factory, tell me: what did the run read, what did it do at each step, where did its work land, and did it really work, or did it only run? Quote the record. Don't change anything.
```

</details>

**4. Find where the failure lives, cheapest first.** Write a prompt that finds the cause, using chapter 11.2. Your prompt works if the possible causes are checked cheapest first, each ruled out or confirmed with evidence from the record, and the accounts the run got wrong are checked against the source files and your step 4 `figures.csv`.

<details>
<summary>Compare with an example prompt</summary>

```text
Using chapter 11.2's five causes (the brief, the inputs, tools and permissions, capacity, task fit), check each one against the record, cheapest first, and say for each: ruled out, or the cause, with the evidence. Then answer: which accounts did the run get wrong, and what would the right result have been? Check the right result against copperleaf/customers.csv, the policy and step-04-three-deliverables/work/claude/figures.csv.
```

</details>

Check its answer yourself, at the two accounts the diagnosis turns on. You already checked both in earlier steps, so you only need what the stale sheet changes:

- **The Lantern Room (C015):** you checked its balance against its current limit in step 09. Now find C015 in `copperleaf/archive/credit-limits-2025.csv` with Ctrl+F (Cmd+F on a Mac): what limit does the old sheet give? Work out 110 percent of each limit yourself, and say whether the balance meets the hold rule (4.1) under each.
- **Harbourline:** you checked its oldest invoice at 72 days overdue under 30-day terms in step 04. Work out by hand what it would be under the archive's 45-day terms. Does it still pass 60?

These two sums are the whole diagnosis, so they are yours, not Claude's. `Log:` both. Then tell Claude the diagnosis in your words, and ask it to write it in `work/incident.md` with the record lines it rests on, quoted.

**5. Fix one thing.** Using [11.3](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/), choose **one** lever (the brief, the inputs or the permissions), the cheapest that removes the cause, and ask Claude to write your choice and why in `incident.md`. For example, name `customers.csv` and the current policy as the only sources in the brief and the KSoR, or take the archive out of what the worker can reach. Make that one change in your copy in `work/`.

**6. Rerun and check it worked.** Write a prompt that reruns `failed-run/brief-as-run.md` with your one fix applied, saved in `work/rerun/`. Your prompt works if the run lists every file it read, uses Copperleaf's date (Monday 2 November 2026), and sends nothing.

<details>
<summary>Compare with an example prompt</summary>

```text
Rerun the job in step-23-when-it-goes-wrong/failed-run/brief-as-run.md, with my one fix from work/incident.md applied, as of Monday 2 November 2026. Save the result in step-23-when-it-goes-wrong/work/rerun/, and at the top list every file you read and the control totals.
```

</details>

Check it against what you have already checked, not by working the stages out again. Press Ctrl+F for `archive` in its list of files read: it should not be there. Ask the thread to use the [work-checker skill](../../docs/work-checker.md) to `compare` the rerun's reminder list with the list you checked in step 05 (`step-05-behind-the-screen/work/reminder-list-run-1.md`), matched on invoice number, comparing amount and stage, saved in `work/rerun/checker-report.md` with its review beside it. Its count and total must match, and each exception is one to explain. Then the edges: is The Lantern Room off the hold list, and is Harbourline's 60-day hold there? `Log:` each, then ask Claude to record "ran" and "worked" separately in `incident.md`, from your log.

**7. Make the fix last.** Move the fix into the setup so it holds for everyone: the brief, the KSoR's credit-limits concept (which names `customers.csv` as the only source, policy 3.2), and the project's knowledge in every app you use. Then make every job say what it checked: add a line to the brief that each run must list the files it read and their dates, and its control totals, at the top of its output. Ask Claude to note each change in `incident.md`.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] All five causes checked, with evidence
- [ ] The rerun changed one thing
- [ ] The record was read before the fix, and quoted.
- [ ] The two sums the diagnosis turns on are yours.
- [ ] One change at a time.
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** First ask the work-checker skill to check each step you worked on (`Use the work-checker skill to check my step NN before I commit.`); anything it lists that you finish at home is fine. Then review **Changes** in GitHub Desktop, make one commit for today's work, naming the steps in its summary, and push. Work you finish at home is committed when it is done.

## Home work after class 12

Do it in the **chat tab** of Claude Desktop, in your project, with the two skills you installed in Step 00. Each prompt below is exact: copy it as it is.

**1. Finish the work.** Instruction 8, the transfer challenge (instruction 9, about 2 hours), instruction 10, **defence 4**, and **capstone checkpoint 3** (bring the documents forward and fix the gaps, about 45 minutes to 1 hour).

**2. The book's Check yourself round,** on your own in the book, with no AI. Write your score for each exam domain in the step's `NOTES.md`: [step 23](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/check-yourself/).

**3. Practice questions.** Each is shown one at a time; answer first, then Claude tells you if you were right, explains why, and answers your questions.

```text
Practice questions for class 12.
```

Want more? The book's own lesson quizzes for the same steps:

```text
Use the practice-questions skill for the book's questions for step 23.
```

**4. Your notes and reflection.** Fill in each step's `NOTES.md` (layout in [the notes template](../notes-template.md)), ending with your reflection: what you learned, what was hard and how you got past it, and what you will learn next on your own.

**5. Check each step before you commit it.** Run this for the step, fix what it lists, then commit and push in GitHub Desktop:

```text
Use the work-checker skill to check my step 23 before I commit.
```

**6. Read for the next class:** the must-read lessons listed under **Before class** on [class 13](class-13.md)'s page.

**7. Submit milestone 5,** last, once everything above is committed and pushed: tag the last commit `milestone-5-done` in GitHub Desktop (**History**, right-click, **Create Tag…**), push, then submit it through the form ([SUBMITTING.md, section 8](../../SUBMITTING.md#8-submit-each-milestone)).
