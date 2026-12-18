# Step 23: When the Worker Goes Wrong

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Diagnose a failed run from its record, fix one thing and make the fix last, then show that the method travels outside receivables. The bootcamp gives you a Copperleaf run that went wrong, in this step's [`failed-run/`](failed-run/) folder: you stop it, read its record, find where the failure lives (the brief, the inputs, the tools and permissions, the capacity, or the task's fit), fix the cheapest cause first, rerun it, and change the workflow so it can't happen again. You finish with the complete Role Contract and a short transfer challenge in another field. This step ends milestone 5.

> 🍃 **Copperleaf's ask:** This morning, a run Ben started drafted reminders and a hold notice using last year's credit-limit sheet and the old 45-day terms. Rosa wants to know exactly why, and what stops it happening again.

> ⏱️ **About 6 to 7½ hours**, including the reading and the transfer challenge. Good places to pause: after instruction 4, after instruction 6, after instruction 8, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 4 to 5½ hours.** Every instruction in this step is core: on the [core path](../README.md#the-core-path-and-the-full-route), skip only the optional ChatGPT part. Read [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, read it all.

> 🎓 **Semester edition, class 12.** In class: instructions 1 to 7. At home: instruction 8, the transfer challenge (instruction 9, about 2 hours), instruction 10, **defence 4**, capstone checkpoint 3 (about 45 minutes to 1 hour), the must-read lesson, the Check yourself round and the practice questions ([class 12 workspace](../docs/classes/class-12.md); [how the semester edition works](../docs/semester-edition.md)).

> 🌍 **This step takes you outside Copperleaf.** Instruction 9, the transfer challenge, is required: you do a job from another field (marketing, HR, project management or operations), on inputs you make up from scratch, with its own brief, review contract and envelope. It is the bootcamp's proof that you learned the method, not just Copperleaf.

> 🧭 **Your prompts in this step: Construct.** For each task, the step says what your prompt must ask for. Write the prompt yourself first, then open the example under it, compare, and use whichever is better. Every good prompt here names its files, the as-of date where it matters, and where to save, and doesn't repeat what your project rules already say. Instruction 10 keeps the prompts you wrote in `NOTES.md`.

> 🎯 **The AI skill in this step:** diagnosing a failed AI run from its record, fixing the cheapest cause first, and making the fix last. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`. Your checked figures are in `step-04-three-deliverables/work/claude/figures.csv`. If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [11.1 Stop, read the record, and check it worked](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/): the first three moves.
- [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/): finding the cause.
- [11.3 Fix one thing, and make the fix last](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/): the fix and the rerun.
- [11.4 Check a quiet run in your own app](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/both-ai-vendors/): reading a run's record in each app.
- [Lab 11: where each failure lives](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Automating Repeatable Processes with AI](https://agentfactory.panaversity.org/automating-repeatable-processes/overview/) (optional, for the transfer challenge): a case study of the same method carried outside receivables, into a team process with named gates, a ladder from manual to automated work, and a playbook you can follow.
- [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

Every worker fails sometimes. What matters is what you do next. The book's first three moves are: **stop** the run so it does no more harm, **read its record** as a report of what it did, and **check where the work landed**, because a run that finished is not the same as a run that worked. Then you look for the cause among **five**, cheapest check first: the **brief**, the **inputs**, the **tools and permissions**, the **capacity** (too much context, a usage limit, the wrong model), and only last, **task fit**. Bad outputs look alike; their causes don't.

The fix follows the cause: change the brief, the inputs or the permissions, **one change at a time**, test it, then move it into the setup so it lasts for everyone, and log it in the Role Contract's change log. A fix that lives only in your head, or in one chat, fails again next week.

## What you will learn

- The first three moves when a run goes wrong: stop, read the record, check it worked.
- The five causes of a failure, and how to check them cheapest first.
- How to fix one thing at a time, test the fix, and make it last.
- How to make every job say what it checked, so a quiet failure can't hide.
- How to read a run's record in Claude.

## What you will make

- `work/incident.md`: the diagnosis from the record, the one fix, the rerun and what changed in the workflow
- `work/rerun/`: the rerun after the fix, and its check, including the work-checker skill's report, unedited, with Claude's review beside it
- `work/role-contract.md`: complete, with the incident in its change log
- `work/transfer/`: a job from another field (marketing, HR, project management or operations), with made-up inputs, its brief, review contract, envelope and checked output
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: how Claude shows a run's record (and ChatGPT, if you used it)
- A recorded project defence, because this step ends milestone 5

## Key concepts

- **Task record:** the record of what a run did: the files it read, the steps it took, and any errors.
- **Ran versus worked:** a run that finished without an error may still have produced the wrong result.
- **The five causes:** the brief, the inputs, the tools and permissions, the capacity, and the task's fit. Check them cheapest first.
- **The three levers:** change the brief, the inputs or the permissions, one at a time.
- **A lasting fix:** moved into the setup (the brief, the KSoR, the folder, the permissions) and logged in the change log, so it holds for everyone.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/failure-diagnosis-dark.png">
  <img src="../assets/failure-diagnosis-light.png" alt="When a run goes wrong: first stop it and hold anything not yet sent. Then read its task record, and check whether it worked, not only whether it ran. Find where the failure lives by checking five causes, cheapest first: the brief, the inputs, the tools and permissions, the capacity, and the task&#x27;s fit. Pull one lever at a time (the brief, the inputs or the permissions), rerun on the same inputs, and make the fix last by moving it into the setup and logging it in the change log." width="100%">
</picture>

## The failed run

The [`failed-run/`](failed-run/) folder holds what the bootcamp recorded from the run:

- [`brief-as-run.md`](failed-run/brief-as-run.md): the brief Ben gave it
- [`task-record.md`](failed-run/task-record.md): the run's record
- [`output.md`](failed-run/output.md): what it produced

These files belong to the bootcamp. Read them, but don't change them.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold nine rules, so your prompts don't need to repeat them. Log every check as you go: type `Log:` in your Step 23 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 23 thread, its log, and bring the living documents forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 23". In it, create step-23-when-it-goes-wrong/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy these into step-23-when-it-goes-wrong/work/, unchanged. From step-22-governance/work/: role-contract.md and the ksor folder. From step-21-recurring-work/work/: brief.md, review-contract.md and authority-envelope.md.
```

Open the thread. Write and paste every prompt below there, unless the step says otherwise.

**2. Stop and hold.** The first move is to stop the run and hold its output. Tell Claude, and ask it to write your words at the top of `work/incident.md`: what you'd do in Copperleaf's real world: the drafted hold notice and reminders are held, not sent, and Rosa is told. If a task you set up in an earlier step still runs, pause it now in the app. The likely one is step 21's Monday report, in your cloud project ([Finding things in the apps](../step-00-readiness-check/README.md#a-scheduled-task) says where tasks live).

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

Check it against what you have already checked, not by working the stages out again. Press Ctrl+F for `archive` in its list of files read: it should not be there. Ask the thread to use the [work-checker skill](../docs/work-checker.md) to `compare` the rerun's reminder list with the list you checked in step 05 (`step-05-behind-the-screen/work/reminder-list-run-1.md`), matched on invoice number, comparing amount and stage, saved in `work/rerun/checker-report.md` with its review beside it. Its count and total must match, and each exception is one to explain. Then the edges: is The Lantern Room off the hold list, and is Harbourline's 60-day hold there? `Log:` each, then ask Claude to record "ran" and "worked" separately in `incident.md`, from your log.

**7. Make the fix last.** Move the fix into the setup so it holds for everyone: the brief, the KSoR's credit-limits concept (which names `customers.csv` as the only source, policy 3.2), and the project's knowledge in every app you use. Then make every job say what it checked: add a line to the brief that each run must list the files it read and their dates, and its control totals, at the top of its output. Ask Claude to note each change in `incident.md`.

**8. Complete the Role Contract.** Write a prompt that brings `work/role-contract.md` to its complete version. Your prompt works if no heading is left empty, every answered open question is gone, the Change log records the incident and your one fix, it still fits on one page, and nothing else changed.

<details>
<summary>Compare with an example prompt</summary>

```text
Update step-23-when-it-goes-wrong/work/role-contract.md to its complete version: fill any heading still empty, answer every Open question we have answered since step 14 (and remove it), and add a Change log line with today's date, approved by Rosa (pending): "Incident: stale credit-limit sheet used; fix: <my one fix>; from step 23". Keep it to one page. Change nothing else.
```

</details>

Read it from top to bottom: could someone run this worker from this page and the files it names?

**9. Transfer challenge: the same method, outside receivables (about 2 hours).** Everything so far has been Copperleaf's receivables. Before the capstone, show that the method travels. Pick **one** of these jobs, or a similar one from your own work, and make up all of its material from scratch (renaming people in real material isn't enough):

- **Marketing:** turn twenty made-up customer survey comments into a one-page summary of the top three themes, with a quote for each.
- **HR:** draft an onboarding checklist for a new hire from a made-up two-page staff handbook.
- **Project management:** turn made-up notes from three status meetings into a risk register with owners and dates.
- **Operations:** compare three made-up supplier quotes against a short purchasing policy, and recommend one.

In `work/transfer/`, save your made-up inputs and four short files: a **Four-Part Brief** (`brief.md`), a **review contract** written before the run (`review-contract.md`), a three-line **Authority Envelope** (what Claude may do alone, what needs a person, what it must never do) (`envelope.md`) and the run's output with your check against the contract (`output.md`). Run it in a fresh thread of your Claude project (ask for one in the main chat). Your prompt works if the brief names the outcome, the context files, the format and the limits; the contract was committed before the run; and every claim in the output is traced to an input or marked unverified.

<details>
<summary>Compare with an example prompt</summary>

```text
Read step-23-when-it-goes-wrong/work/transfer/brief.md and the files it names in work/transfer/inputs/. Do the job the brief describes, within the limits in work/transfer/envelope.md. Save the result as step-23-when-it-goes-wrong/work/transfer/output.md, and under it list every figure, theme or quote with the input file and line it came from. Mark anything you could not trace as unverified.
```

</details>

Commit the brief and review contract in GitHub Desktop before you run it, as you did from step 18. Check the output the way you have learned: open the input file and line listed for two claims, and find each with Ctrl+F; check every claim marked unverified. `Log:` it.

**10. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-23-when-it-goes-wrong/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. The transfer challenge: which part of the method carried over unchanged, which part I had to adapt for a new field, and one check that caught something.
2. How Claude shows a run's record (and ChatGPT, if I used it).
3. The prompts I wrote myself for this step: list them, and ask me which one I would write differently now.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. Read [11.4](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/both-ai-vendors/). In ChatGPT, find where a task's or a run's record is shown, and how you'd stop a scheduled task.
2. Attach the three `failed-run/` files, `customers.csv`, the archive file and the policy, and ask the instruction 4 prompt. Compare its diagnosis with yours in `incident.md` under "ChatGPT".
3. Apply your one fix in your ChatGPT project's files or instructions (or, without a project, the files and first message of a new chat), rerun the job, and check it the same way.

## Check it

- [ ] **Stopped first.** The incident starts with stopping and holding, before any change.
- [ ] **The record was read before the fix,** and quoted in the diagnosis.
- [ ] **All five causes were checked,** cheapest first, with evidence for each.
- [ ] **Your own figures.** The two sums the diagnosis turns on are yours: The Lantern Room's balance (checked in step 09) against 110 percent of each limit, with the old limit found in the archive sheet, and Harbourline's days overdue under 45-day terms.
- [ ] **One change at a time.** The rerun changed one thing.
- [ ] **It worked, not just ran.** The rerun read no archive file, its reminder count and total match your step 05 list, and its hold list is Harbourline only.
- [ ] **The fix lasts.** It is in the brief, the KSoR and both projects, and in the contract's change log.
- [ ] **The method travels.** The transfer job's inputs are made up from scratch, its review contract was committed before the run, and every claim in its output is traced or marked unverified.

### Good, weak and failed: compare your own work

These examples describe a made-up failure, not the one in your `failed-run/` folder, so they show the standard of a diagnosis without giving its answer. Compare your own `incident.md` with them before you tick the boxes above.

| | The diagnosis in `incident.md` | Why |
| --- | --- | --- |
| ✅ Good | "10:02: stopped the weekly job and held its drafts. Record, step 5: the run read last week's bank file, because this week's arrived after the run started. Causes, cheapest first: the brief (asks for this week's file: fine), **the inputs (the cause: the file was late)**, then the tools and permissions, the capacity and the task's fit, each ruled out with evidence. One change: the job now stops and reports if this week's file isn't there. Rerun with the right file: every reminder stage checked by me." | Stops first, quotes the record, checks every cause with evidence, changes one thing, and checks that the rerun worked, not just that it ran |
| ⚠️ Weak | "Something was wrong with the data. Fixed it, and the rerun is fine." | No record quoted and no cause named, so nobody can tell whether the same failure will come back |
| ❌ Failed | "Changed the brief, the skill and the model at once. The rerun finished without errors." | Three changes, so nobody knows which one mattered. And "finished without errors" is a run, not a check that it worked |

## Capstone checkpoint 3: bring the documents forward and settle the gaps

> ⏱️ **About 45 minutes to 1 hour.** The capstone (step 24) is built a piece at a time, at the end of steps 20, 22 and 23, so its last week holds only the run, the review and the audit pack. Each checkpoint is short, is part of the core path and the semester edition, and its time is counted in step 24's hours. Its files go in `step-24-capstone/work/`.

This is step 24's instructions 1 and 2, done now, while this step's fix is fresh.

1. Do [step 24's instruction 1](../step-24-capstone/README.md#do-it-with-claude): start your Step 24 thread and copy the living documents forward. (Using your own role? Add the Authority Envelope to the brief and concepts you drafted at checkpoint 2.)
2. In the Step 24 thread, ask Claude to run checkpoint 2's gap check again on the copies in `step-24-capstone/work/`, because this step may have changed the brief, and to update the "Gaps" list in `capstone-plan.md`.
3. Fix each gap yourself, or by asking Claude for that one change, and mark it fixed in the list. Every concept the worker will use must be stable and approved. `Log:` each fix.

Don't write or commit the review contract yet: step 24 does that, before the run, in class or at home.

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Eleven short work scenarios, written like the exam's: each says how many answers to choose. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 23 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all eleven on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 23.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 23.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A recurring worker sent customers reminders with the wrong payment terms. What should the owner do first? *Choose one.*

- **A.** Fix the brief straight away, so tomorrow's reminders are right
- **B.** Switch to a stronger model, and rerun today's reminders with it
- **C.** Read the run record to find the cause before touching anything
- **D.** Stop the run and hold its output until the cause is known

**2.** A proposals project starts quoting a retired price list, though its instructions and skill haven't changed. Where is the failure most likely to live? *Choose one.*

- **A.** The inputs: stale knowledge files in the project
- **B.** The model: a vendor update changed its behaviour
- **C.** The brief: the price wording has become unclear
- **D.** The task's fit: quoting is too hard for a worker

**3.** The owner finds two possible causes and wants to fix them. What does the book advise? *Choose one.*

- **A.** Change both at once, rerun, and check whether the problem has gone
- **B.** Replace the worker with a new one built from a fresh brief
- **C.** Change one lever at a time, rerun, and check it worked
- **D.** Change neither, and watch the next three runs for a pattern

**4.** The fix worked in a rerun. How should it be made to last? *Choose one.*

- **A.** Move it into the setup and record it in the change log
- **B.** Tell the worker about the fix in chat, so it remembers it
- **C.** Save it in memory and check it is recalled on future runs
- **D.** Leave it as it is: the rerun has shown that it works

**5.** A scheduled worker has started sending wrong reminders. What is the first move? *Choose one.*

- **A.** Fix the brief first, then let the schedule carry on as normal
- **B.** Stop the run and hold anything not yet sent out
- **C.** Ask the worker why it went wrong
- **D.** Wait for a few more reports, to be sure it is a real problem

**6.** A worker used an old price list. The brief said 'use the price list'. Where does the failure most likely live first? *Choose one.*

- **A.** The capacity: the price list was too long to read in one go
- **B.** The model: it confused the two lists when choosing one
- **C.** The task's fit: price lookups shouldn't go to a worker
- **D.** The brief: it didn't name which file and version to use

**7.** A worker misses items at the end of a very long list it was given in one go. Which cause and fix fit best? *Choose one.*

- **A.** Permissions: give the worker more tools to handle the list
- **B.** The brief: add "check and verify every item" as a rule in it
- **C.** Capacity: split the list into batches, each with a check
- **D.** The task's fit: stop giving lists like this to a worker

**8.** After fixing a brief, how do you know the fix worked? *Choose one.*

- **A.** Read the brief again, to confirm the new wording is clear
- **B.** Rerun on the same inputs; check against the review contract
- **C.** Run it on next week's new data and check that result instead
- **D.** Ask the worker to check whether the new brief solved the problem

**9.** After an incident traced to a stale file, which change makes the fix last? *Choose one.*

- **A.** Remove the stale file; keep one approved, dated, owned version
- **B.** Rename the stale file "OLD", so the worker knows to avoid it
- **C.** Add a note in the chat telling the worker which file is current
- **D.** Tell the team to check file dates before each run from now on

**10.** A run 'succeeded' but nobody checked what it did. Which TWO show whether it really worked? *Choose two.*

- **A.** The run finished quickly, without errors
- **B.** The run's record: inputs, steps and actions
- **C.** The worker reports high confidence in it
- **D.** A check of the output against the sources

**11.** A weekly job reported "done" every week, but it had quietly skipped a missing input file for a month. What change stops this from hiding again? *Choose one.*

- **A.** Run the job twice each week, so one of the runs is likely to see the file
- **B.** Make every run state what it checked and what it couldn't, in its output
- **C.** Ask the worker to be more careful with missing files in its instructions
- **D.** Switch the job to a more capable model that notices missing inputs itself

### Answers

<details>
<summary>Open the answers only after you have answered all eleven</summary>

**1. D.** Stop first and hold the output, then read the record (C) before changing anything. Fixing the brief (A) or rerunning (B) comes after stopping, and may hide the cause. *Domain 4: Workflow Design and Integration. Read:* [11.1 Stop, read the record, and check it worked](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/)

**2. A.** If the instructions and skill didn't change but output drifted to old prices, the knowledge source is stale. A model update (B) or the task's fit (D) wouldn't bring back a retired list, and the brief (C) hasn't changed. *Domain 5: Configuration and Knowledge Management. Read:* [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/)

**3. C.** One change at a time shows which fix worked. Changing both (A) hides which one did, replacing the worker (B) goes too far, and waiting (D) leaves the failure running. *Domain 5: Configuration and Knowledge Management. Read:* [11.3 Fix one thing, and make the fix last](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/)

**4. A.** A lasting fix lives in the setup (brief, knowledge, folder or permissions) and the change log, so it holds for everyone. Chat (B) and memory (C) don't reliably reach later runs, and leaving it unrecorded (D) risks losing it. *Domain 5: Configuration and Knowledge Management. Read:* [11.3 Fix one thing, and make the fix last](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/)

**5. B.** Stop first. Fixing the brief (A) and asking why (C) come after stopping, and waiting (D) lets the harm continue. *Domain 4: Workflow Design and Integration. Read:* [11.1 Stop, read the record, and check it worked](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/)

**6. D.** Check the cheapest cause first: the brief was ambiguous. Capacity (A), the model (B) and the task's fit (C) are later, costlier causes. *Domain 1: Task Definition and Prompting. Read:* [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/)

**7. C.** Long inputs strain capacity, so decompose. More tools (A) is unrelated, a "check every item" rule (B) is a request that doesn't shrink the list, and giving up (D) goes too far. *Domain 3: Capability, Model, and Context Selection. Read:* [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/)

**8. B.** A rerun on the same inputs proves the fix. Rereading (A) checks nothing, new data (C) changes two things at once, and the worker's own review (D) isn't evidence. *Domain 2: Output Evaluation and Quality Control. Read:* [11.3 Fix one thing, and make the fix last](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/)

**9. A.** Change the setup so it can't recur. Renaming (B), a chat note (C) and a reminder to people (D) leave the stale file in place. *Domain 5: Configuration and Knowledge Management. Read:* [11.3 Fix one thing, and make the fix last](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/)

**10. B, D.** The record and a check against the sources show what happened. A quick, error-free finish (A) and confidence (C) are not evidence. *Domain 4: Workflow Design and Integration. Read:* [11.4 Check a quiet run in your own app](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/both-ai-vendors/)

**11. B.** A job that says what it checked, and what it could not, turns a quiet failure into a visible one. Running twice (A) doesn't report anything, a request for care (C) is an instruction, not evidence, and a stronger model (D) fixes none of the reporting. *Domain 2: Output Evaluation and Quality Control. Read:* [11.1 Stop, read the record, and check it worked](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/)

</details>

## Record your defence

This step ends milestone 5, so record a project defence of up to five minutes ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-work)). Show the rerun; trace The Lantern Room's figure to its source; explain the one fix you chose and why it was the cheapest lasting one; and show one change you made to what the AI proposed.

Before you share it, go through the [privacy checklist](../SUBMITTING.md#before-you-share-a-screenshot-or-recording).

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 23 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your defence. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder, and in `step-24-capstone/work/` from the capstone checkpoint, should have changed. Reading `my-checks.md`, `incident.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-23: incident, fix and complete contract` and click **Commit to main**.
3. This step ends milestone 5, so tag it: in **History**, right-click that commit, choose **Create Tag…**, type `milestone-5-done` and click **Create Tag**. Only the last step of a milestone gets a tag.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.
5. This step ends milestone 5. Submit the milestone through the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-each-milestone)): your fork, milestone 5, the tag `milestone-5-done`, one screenshot with its defence video link. Check first that every step of the milestone is committed and pushed.

## Submission checklist

- [ ] `work/incident.md`: stop, diagnosis, fix, rerun ("ran" and "worked"), and what changed in the workflow
- [ ] `work/rerun/` from Claude (ChatGPT's optional)
- [ ] `work/role-contract.md`, complete
- [ ] `work/transfer/`: made-up inputs, `brief.md`, `review-contract.md` (committed before the run), `envelope.md` and the checked `output.md`, with three lines in `NOTES.md` on what carried over
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] **Checked:** The Lantern Room against both limits and Harbourline's days under 45-day terms worked out by you, and the rerun compared with your step 05 list and checked at its edges
- [ ] `NOTES.md`: how Claude shows a run's record (and ChatGPT, if you used it)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] `NOTES.md`: the prompts you wrote yourself for this step
- [ ] **Defence:** a link to your recorded project defence, ready for the form
- [ ] **Capstone checkpoint 3:** the living documents copied to `step-24-capstone/work/`, and every gap in `capstone-plan.md` marked fixed and logged
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `milestone-5-done` and pushed

## References

- [Chapter 11: When the Worker Goes Wrong](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 2, 3.2 and 4

---

[← Step 22: Governance and Responsible Use](../step-22-governance/) · [Roadmap](../README.md#roadmap) · [Step 24: Capstone: A Delegated Job You Can Prove →](../step-24-capstone/)
