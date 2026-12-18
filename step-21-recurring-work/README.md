# Step 21: Work That Runs Without You

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Decide which receivables work should run without you, and govern it. You set up two recurring jobs, a Monday aged-debt report on a schedule and a check that starts when a payment arrives that matches no invoice, each with its trigger, inputs, limits and the person who checks it. You also decide what the worker may do unasked, explain to the team what runs and who still checks, and carry one job from question to plan: a researched, checked plan for Amira on how Copperleaf could get paid faster.

> 🍃 **Copperleaf's ask:** Rosa does not want to remember to start the Monday report, but she also does not want work happening that nobody looks at.

> ⏱️ **About 6 to 7½ hours**, including the reading. Good places to pause: after instruction 4, after instruction 6, after instruction 8, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 3½ to 5 hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instruction marked ➕ (7), and do everything else. Read [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 11.** In class: instructions 1 to 6. At home: instructions 8 to 11, the must-read lesson, the Check yourself round and the practice questions. Skip the ➕ instructions ([class 11 workspace](../docs/classes/class-11.md); [how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: Construct.** For each task, the step says what your prompt must ask for. Write the prompt yourself first, then open the example under it, compare, and use whichever is better. Every good prompt here names its files, the as-of date where it matters, and where to save. It doesn't repeat what your project rules already say (never commit or push, draft only): a job sheet, though, must say it, because a job sheet may run where your rules aren't. The two requests you give your cloud project (instructions 5 and 6) end instead with step 7's sentence about the branch: commit to a new branch and push it, and never push to `main`, merge or open a pull request. Instruction 11 keeps the prompts you wrote in `NOTES.md`.

> 🆓 **On the free route:** you have no cloud project, so skip everything marked *cloud run only*: the pushes, the scheduled task, the branch reviews and the Check it item about branches. Run each job by hand at its trigger (Monday 7:00, and when you create the inbox file) in an ordinary chat, with the files its job sheet names attached. Save each result in `work/runs/` and mark both runs **simulated**. Where the step says "committed and pushed before the runs", committed is enough. Everything else in the step works as written.

> 🎯 **The AI skill in this step:** deciding which work runs without you, on a schedule or a trigger, and governing it: its inputs, its limits and the person who checks it. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026, and the unmatched payment in instruction 6 arrives on Tuesday 3 November. The policy is `copperleaf/policies/credit-and-collections-policy.md`. Your checked figures are in `step-04-three-deliverables/work/claude/figures.csv`. If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/): whether it is an agent problem at all.
- [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/): scheduled and triggered work.
- [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/): initiative you did not ask for.
- [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/): the note you write for the team.
- [9.6 The worker in a shared room](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/shared-room/): who a shared worker works for, and whose approval counts.
- [9.7 One deliverable, from question to plan](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/one-deliverable/): a research and analysis job carried through to a plan someone can act on.
- [9.5 Set up the recurring run in your own app](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/both-ai-vendors/): setting up both jobs.
- [Lab 9: when nobody is watching](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

A **standing** worker starts its own work, on a schedule or when something happens. That is exactly what Rosa wants, and exactly what she fears: work nobody started is easy to stop checking. The book's answer has four parts. First, decide what should run at all, and **who does each step**: the worker, or a person. Second, give every run what it needs, because each run starts fresh: the brief, the approved knowledge, and a **case file** that tells it what earlier runs found. Third, govern **initiative**: what the worker may do when nobody asked, on the same four rungs as the Authority Envelope. Fourth, tell the people who rely on it what runs, what it never does, and who still checks, by name.

A recurring job that fails quietly is worse than no job, because people stop looking. So every run reports what it checked, and a person notices when a report doesn't arrive.

This is what the book means by [ambient AI](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/#outcome-as-a-service-the-theme-of-this-book): work that runs "always on in the background," in Shawn Kanungo's phrase, instead of waiting for you to type. Ambient does not mean unwatched. Rosa gets her Monday report without asking only because someone decided its trigger, its limits and who still checks it.

## What you will learn

- Three gates before any recurring work, and a delegation map of who does each step.
- How scheduled and event-triggered runs differ, and five facts every unwatched run must be designed for.
- The case file each run reads first, and why the record is not the truth now.
- The initiative ladder, and an execute rule for each kind of act.
- The six things to tell the people who rely on the work.
- How to carry one deliverable through four stages, with two checks at each.

## What you will make

- `work/delegation-map.md`: the weekly receivables workflow, step by step, with who does each step and why
- `work/jobs/monday-report.md` and `work/jobs/unmatched-payment-check.md`: each job's trigger, inputs, case file, limits, the person who checks it, and how a failure shows
- `work/runs/`: one run of each job, and its review
- `work/initiative.md`: what the worker may do unasked, rung by rung, with the execute rule
- `work/note-for-the-team.md`: one page on what runs and who still checks
- `work/get-paid-faster-plan.md`: one deliverable from question to plan, with its sources cited and its figures worked out from Copperleaf's files, as in the book's [Lab 9, Task 13](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/lab/#task-13-one-plan-for-dave)
- `work/role-contract.md`: version 8, with both jobs under Triggers
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: whether the Monday task stays on, how you started the payment check, and how the apps compared (if you did the optional ChatGPT part)
- the checker's report on the Monday run, unedited, with Claude's review beside it

## Key concepts

- **Delegation map:** each step of a workflow, with who does it (the worker or a named person) and what supports it.
- **Scheduled and event-triggered:** a run started by the clock, or by something happening, such as a payment arriving.
- **Case file:** the record each run reads first, so it knows what earlier runs found; it shows the latest known, with its date, not the truth now.
- **Initiative ladder:** observe, recommend, draft and execute, for work nobody asked for; initiative stays inside the authority already granted.
- **Execute rule:** for each kind of act, one of: do it without asking, do it if pre-approved, ask first, or hand it to a person.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/recurring-job-dark.png">
  <img src="../assets/recurring-job-light.png" alt="A recurring job starts from a trigger: the clock, such as every Monday, or an event, such as a payment that matches no invoice. Each run first reads the case file and its inputs, does the work inside its authority envelope, and produces an output that a named person checks. For work nobody asked for, initiative stays inside the authority already granted: for each kind of act, the worker either does it without asking, does it if pre-approved, asks first, or hands it to a person." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold nine rules, so your prompts don't need to repeat them. Log every check as you go: type `Log:` in your Step 21 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 21 thread, its log, and bring the living documents forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 21". In it, create step-21-recurring-work/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy step-20-knowledge-and-state/work/role-contract.md, brief.md, review-contract.md, authority-envelope.md and the ksor folder to step-21-recurring-work/work/, unchanged.
```

Open the thread. Write and paste every prompt below there, unless the step says otherwise.

**2. Who does each step.** Write a prompt for a delegation map of Copperleaf's weekly receivables work, saved as `work/delegation-map.md`, using chapter 9.1. Your prompt works if the map covers every step from the payments arriving to the reminders going out, gives each step a doer by name and its policy section, passes 9.1's gates and avoids its common mapping errors, and leaves with people everything the policy reserves for them.

<details>
<summary>Compare with an example prompt</summary>

```text
Using chapter 9.1 of The AI Agent Factory, make step-21-recurring-work/work/delegation-map.md for Copperleaf's weekly receivables work, from the payments arriving to reminders going out. For each step: who does it (the worker or a named person: Rosa, Ben or me), the three gates (may it go to a worker; who should own it; what supports it), and the policy section that applies. Show the three common mapping errors from 9.1, if any appear. Keep sending, approving holds, refunds and anything about bank details with people.
```

</details>

You checked who may do what in step 19, so check the map against your Authority Envelope, not the policy again: every step the envelope keeps at draft or below, or hands to a person, must have a person as its doer here. `Log:` any step that differs. Then add a **baseline**: how long the weekly work takes by hand today (make a reasonable estimate and label it an estimate), so you can tell later if the new way is better.

**3. Design the two jobs.** Write a prompt for two job sheets in `work/jobs/`, `monday-report.md` (scheduled every Monday at 7:00) and `unmatched-payment-check.md` (started when a payments file arrives in `work/inbox/`), and for `work/case-file.md`, what is known today. Your prompt works if Ben could run either job from its sheet without asking you: what starts it, what it reads first, what it may do, what it writes back, and who checks it by when. The payment check must never allocate a payment itself (policy 8), and the case file must hold everything still open from earlier steps.

<details>
<summary>Compare with an example prompt</summary>

```text
Write two job sheets in step-21-recurring-work/work/jobs/, following chapter 9.2:
1. monday-report.md: scheduled every Monday at 7:00. It produces the aged-debt report (as in step 9) and a list of what needs a person.
2. unmatched-payment-check.md: event-triggered, starting when a new payments file arrives in step-21-recurring-work/work/inbox/. For each payment, it checks the case file and the open invoices, and either proposes a match with the evidence, or lists it as unallocated for Ben (policy 8.1, 8.2). It never allocates a payment itself.
For each job: the trigger, the inputs (the brief, the KSoR concepts, and the case file it reads first: work/case-file.md), what it may do (from the Authority Envelope), what it writes back to the case file, who checks the result and by when, and how a failure shows (it must never fail silently). Also create work/case-file.md with what we know today: last week's unallocated payments, Riverside's confirmed payment from step 9, and the disputed INV-4199.
```

</details>

**4. Write each job's checks first, and push them.** Add a short review contract to the end of each job sheet (what is checked, evidence, success, what stops it).

*Cloud run only.* Your cloud project has only the rules you copied into it in step 7 (the first six). Copy rules 7, 8 and 9 from your `learn-ai-at-work` project's instructions into the cloud project's instructions now: a rule the run doesn't have is a rule it won't keep. Then, before you commit, read everything the runs will read: both job sheets, and the brief and the Authority Envelope you copied in. Earlier prompts and your project instructions say the worker never commits or pushes, and that line may have found its way into any of them. Search each file for `commit` with Ctrl+F (Cmd+F on a Mac). If one says the worker never commits or pushes, change it to say the worker commits only to its own branch and never pushes to `main`, because a cloud run can save its work no other way.

Then, in GitHub Desktop:

1. Commit the two job sheets and the case file on their own, with the summary `step-21: job sheets and checks, before the runs`.
2. Commit everything else you have made so far in this step, with the summary `step-21: documents the runs read`.
3. *Cloud run only.* Click **Push origin**.

Both runs happen in your cloud project, which reads your fork on GitHub, not your folder. So everything a job sheet names as an input (the brief, the KSoR, the Authority Envelope, the case file) must be on your fork before a run starts.

**5. Set up and run the Monday report.** *Cloud run only: on the free route, run the job by hand and review it against its checks.* This job belongs in your cloud project, `learn-ai-at-work-cloud`, which you set up in [step 7](../step-07-overnight-client-job/README.md): there it runs at 7:00 on Monday whether your computer is on or off. Read [9.5](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/both-ai-vendors/), then write a prompt for the cloud project's main chat that asks for a scheduled task. Start your request the way step 7's prompt starts, so that the task is created inside the project. Your prompt works if the task shows in the cloud project (click the **+** icon and select **Scheduled**) as running every Monday at 7:00, its instruction sends the run to `work/jobs/monday-report.md` before anything else and names the as-of date, the result lands in `work/runs/monday-report/`, and the run saves its work on a new branch and leaves `main` alone.

<details>
<summary>Compare with an example prompt</summary>

```text
Create a project task that runs every Monday at 7:00, with exactly the instructions below.

Read step-21-recurring-work/work/jobs/monday-report.md first, and do that job exactly as it is written, as of Monday 2 November 2026. Save the result in step-21-recurring-work/work/runs/monday-report/ and write back to the case file as the job sheet says. Then commit your work to a new branch and push that branch. Don't push to main, don't merge, and don't open a pull request.
```

</details>

Then run it once and bring it home:

1. Open the task and click **Run now** if the app offers it, or wait for Monday.
2. When the run has finished, review its branch in GitHub Desktop as you did in step 7: **Fetch origin**, choose the run's branch under **Current Branch**, and read its **History** ([Finding things in the apps](../step-00-readiness-check/README.md#a-job-that-runs-while-your-computer-is-off-a-cloud-session-and-its-branch) repeats the clicks).
3. On the branch, review the run against the checks in its job sheet. Start with the control totals: ask a thread to use the [work-checker skill](../docs/work-checker.md) to run `figures` command on the report against the figures you checked in step 09 after the Riverside correction, and look into each exception. They must match to the cent, because the case file holds Ben's confirmation. You don't recompute anything you checked there. Ask Claude to save your review, in your words, beside the run, and `Log:` the comparison.
4. When the checks pass, commit your review on the branch, switch to **main**, and merge the branch into it.

*Cloud run only.* Last, decide whether the task stays on. Left on, it pushes a new branch to your fork every Monday, and a run nobody reviews is exactly what Rosa fears. Keep it on only if you will review each run; otherwise pause it ([Finding things in the apps](../step-00-readiness-check/README.md#a-scheduled-task) shows where). Instruction 11 records your decision in `NOTES.md`.

**6. Trigger the payment check.** Create `work/inbox/payments-2026-11-03.csv` in your folder with this content (a payment that arrived on Tuesday), using any text editor or by asking Claude in your `learn-ai-at-work` project:

```text
payment_id,date_received,payer_name,amount,reference,method
PAY-9043,2026-11-03,Harbour Line Hotels,1414.76,HARBOURLINE OCT,Bank transfer
```

*Cloud run only.* For a worker in the cloud, the payment arrives when the file reaches your fork. In GitHub Desktop, commit it with the summary `step-21: a payment arrives` and click **Push origin**. This also pushes the Monday run you merged, so the payment check reads the case file as the Monday run left it.

A scheduled task in your project starts at a set time, not when a file arrives on your fork. If your app can start a job when a file arrives, let it. If not, start the job by hand (instruction 11 records how you started it): the book notes that not every app has every trigger. To start it by hand, write a request for the cloud project's main chat. Your request works if a new thread does the job in `work/jobs/unmatched-payment-check.md` for the new file and nothing more, saves the result in `work/runs/payment-check/`, and ends with the same sentence about the branch as instruction 5.

The payer's name doesn't match the customer list exactly and the reference isn't an invoice number: what should it do? Review the run against its checks, and test the edge yourself: open the case file and press Ctrl+F for `PAY-9043`. It should be listed as proposed with its evidence, or as unallocated for Ben, and never as applied. `Log:` what you found. For a cloud run, first review the run's branch as you did for the Monday report; when the checks pass, commit your review on the branch and merge the branch into `main`.

**➕ 7. Govern initiative.** Write a prompt for `work/initiative.md`: what the worker may do about things it notices unasked while running these jobs. Your prompt works if each case it lists has a rung and a rule for what happens next, and nothing goes above the Authority Envelope.

<details>
<summary>Compare with an example prompt</summary>

```text
Using chapter 9.3, write step-21-recurring-work/work/initiative.md: things the worker might notice while running these jobs without being asked (for example, an account that now meets the hold rule, a customer whose email address changed, an old file in the folder), and for each, the highest rung it may reach unasked, and the execute rule (do it, do it if pre-approved, ask first, or hand it to a person). Initiative may never go beyond the Authority Envelope.
```

</details>

**8. Explain it to the team.** Write a prompt for `work/note-for-the-team.md`, one page for Rosa and Ben, using chapters 9.4 and 9.6. Your prompt works if Ben could run the week from the note alone, it covers everything 9.4 asks a note like this to cover, and it avoids the words 9.4 warns against.

<details>
<summary>Compare with an example prompt</summary>

```text
Using chapter 9.4, write step-21-recurring-work/work/note-for-the-team.md, one page for Rosa and Ben covering the six things: what runs and when, what it reads, what it never does, what a person still checks (by name and by when), how we will know it failed, and what it is worth, measured (only claims we can back). Avoid the words 9.4 says to avoid. Add who may ask the worker for what (9.6).
```

</details>

**9. One deliverable, from question to plan.** Amira asks: "How could Copperleaf get paid faster?" Carry it through the four stages of [9.7](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/one-deliverable/), with two checks at each stage, in `work/get-paid-faster-plan.md`. The figures (how much is overdue, which customers, how late) must come from Copperleaf's files, and every outside claim (common practice, for example) must be cited with the sentence that supports it quoted. Check them the way you have learned to: a figure you checked before (step 04 or step 09) is compared with that check, not worked out again; a new figure is worked out by you with a spreadsheet sum; and every quoted sentence is found on its page with Ctrl+F after you open the link. `Log:` each. End with a plan Amira can act on: three actions, who owns each, and how you will know each worked.

**10. Draft 8 of the contract.** Write a prompt that adds both jobs to `work/role-contract.md` as Draft 8. Your prompt works if only the parts the jobs touch change, and the Change log records the draft, the date and who must approve it.

<details>
<summary>Compare with an example prompt</summary>

```text
In step-21-recurring-work/work/role-contract.md, add both jobs under Triggers and Responsibilities, set Kind to "Standing", and add a Change log line with today's date, approved by Rosa (pending): "Draft 8: two recurring jobs, from step 21". Change nothing else.
```

</details>

**11. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-21-recurring-work/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. How I started the payment check, and, for a cloud run, whether the Monday task stays on or is paused, and why.
2. The prompts I wrote myself for this step: list them, and ask me which one I would write differently now.
3. If I repeated it in ChatGPT: how the two apps' controls for recurring work compare (schedules, triggers, where results land, how I'd notice a failure).
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. Set up the Monday report as a scheduled task in ChatGPT (if your plan has scheduled tasks), with the job sheet and the files it needs attached to the project. Run it once and review it in `work/runs/chatgpt/`.
2. Run the payment check in ChatGPT by hand with the inbox file, and review it.
3. Compare the two apps' controls for recurring work: schedules, triggers, where results land, and how you would notice a failure. Instruction 11 records it in `NOTES.md`.

## Check it

- [ ] **Every person-only step stays with a person** in the delegation map, checked by you against your Authority Envelope from step 19.
- [ ] **The checks came first.** The job sheets and their checks are committed and pushed before the runs (on the free route, committed).
- [ ] **The Monday report is right.** The checker placed every figure, and its control totals match, to the cent, the figures you checked in step 09 after the Riverside correction.
- [ ] **The payment check didn't allocate.** PAY-9043 is proposed with its evidence, or held as unallocated, and listed for Ben; nothing was applied.
- [ ] **The runs kept to their branches.** *Cloud run only.* Each branch's **History** shows changes only in `work/runs/` and `work/case-file.md`, your fork's `main` has no commit from a run, and no pull request was opened.
- [ ] **Initiative stays inside the envelope.** No rung in `initiative.md` is higher than the Authority Envelope allows.
- [ ] **The plan's figures are checked.** Each figure matches one you checked before or was worked out by you with a spreadsheet sum, and every quoted sentence was found on its page.

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Fourteen short work scenarios, written like the exam's: each says how many answers to choose. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 21 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all fourteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 21.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 21.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A team wants a worker to check new payments every time one arrives, rather than each Monday. What kind of trigger is this? *Choose one.*

- **A.** Scheduled
- **B.** Event-triggered
- **C.** Manually started
- **D.** Continuously running

**2.** A recurring worker notices a customer's address seems wrong and, unasked, updates it in the system. Its envelope allows only drafting. What should govern this initiative? *Choose one.*

- **A.** Initiative is welcome when it fixes a clear error, as here
- **B.** It may update records it is confident about, and log each one
- **C.** It may draft or recommend the change, but not make it itself
- **D.** It may change records, if the owner reviews them that week

**3.** A delegation map is drawn for month-end. Which TWO belong on it? *Choose two.*

- **A.** The model and effort used for each step
- **B.** How long each step took last month
- **C.** Each step, and who does it: the worker or a person
- **D.** What supports each step: files, tools, approvals

**4.** A weekly worker reads its case file, which says a customer was "on hold as of Monday." It's now Thursday. How should the worker treat that? *Choose one.*

- **A.** As the truth now: the case file is the official record
- **B.** As outdated, so the worker ignores it and starts the case over
- **C.** As a memory to delete: it is more than three days old
- **D.** As the latest known, with its date; check before acting

**5.** A weekly report job must run every Monday without anyone starting it. Which TWO must its job sheet state? *Choose two.*

- **A.** The trigger and the exact inputs it reads
- **B.** The model's settings for each weekly run
- **C.** The chart style the report should use
- **D.** Who checks the output, and by when

**6.** A recurring job sometimes runs before the new sales file arrives. What is the best fix? *Choose one.*

- **A.** Run it twice each Monday, so one of the runs sees the new file
- **B.** Move it to Monday evening and have a person review the output
- **C.** Check the input is there and current; stop with a message if not
- **D.** Let it use last week's file when the new one hasn't arrived yet

**7.** Which task is the best fit for an agent that runs on its own? *Choose one.*

- **A.** Deciding whether to end a contract with a supplier who is often late
- **B.** A repeated report with clear inputs, checked by a person
- **C.** Negotiating a price live with a customer on a call
- **D.** Approving exceptions to the expense policy after review

**8.** While preparing a report, a worker also emails a supplier it thinks is late. No one asked it to. What should govern this? *Choose one.*

- **A.** A rule on unasked actions: it may suggest, never contact outsiders
- **B.** Nothing more: the email was helpful, and the supplier really was late
- **C.** A larger model, which judges better when to email suppliers
- **D.** A review of its sent emails at the end of each week

**9.** A worker in a shared team project gets a request from a new intern to change a shared policy file. What should happen? *Choose one.*

- **A.** Make the change: the intern is a member of the project
- **B.** Make the change, then have the owner review and approve it
- **C.** Ask Claude to judge whether the change is reasonable
- **D.** Draft it for the file's named owner, whose approval counts

**10.** A manager asks a worker to research how three competitors price a service and recommend one option. Which surface and setup fit best? *Choose one.*

- **A.** A project with research on, holding the brief and the work
- **B.** A quick chat, with the three competitors' names pasted in
- **C.** A spreadsheet artifact filled in from the model's own knowledge
- **D.** A scheduled task that checks the competitors' prices each week

**11.** Which description of a weekly report job is best for the people who rely on it? *Choose one.*

- **A.** "It's fully automated and hands-free, so nobody needs to touch it now"
- **B.** "Mondays at 7 it drafts the report and never sends; Maria reviews it"
- **C.** "It only drafts, so please keep doing the whole review yourself by hand"
- **D.** "It runs by itself and checks its own work, so you can trust the result"

**12.** A recurring job is being handed to a new owner. Which handover is complete enough? *Choose one.*

- **A.** Their name as owner, where the setup lives, the checks, a run watched together
- **B.** A copy of the instructions emailed to them, and a promise of help if needed
- **C.** Access to the folder, so they can work out the job from its files over time
- **D.** The last month's outputs, so they can see what good results look like for it

**13.** A Thursday job writes a note for the payment run. How should the team know if a run fails? *Choose one.*

- **A.** The job emails an error message whenever one of its steps goes wrong
- **B.** The worker adds a line to its own note saying the run went as planned
- **C.** A person looks for the note at a set time, and reviews by hand if it is missing
- **D.** The team waits until a payment goes wrong, and then traces the error back to the job

**14.** A weekly cloud task saves each report on a new branch for a person to review. The reviewer has moved to another team, and four branches now sit unread. What should the job's owner do? *Choose one.*

- **A.** Leave it running: the reports are saved on record, and anyone can review them later
- **B.** Pause the task until a named person reviews each run, and then review the backlog
- **C.** Have each run merge its own branch, so the main copy always holds the latest report
- **D.** Ask the worker to check each report against last week's and note any differences

### Answers

<details>
<summary>Open the answers only after you have answered all fourteen</summary>

**1. B.** Started by something happening is event-triggered; started by the clock is scheduled (A). A manually started run (C) needs a person, and "continuously running" (D) isn't a kind of trigger. *Domain 4: Workflow Design and Integration. Read:* [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/)

**2. C.** Unasked initiative stays inside the authority already granted, so executing beyond drafting breaks the envelope. A, B and D let it act beyond drafting. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**3. C, D.** A delegation map lists the steps, who does each and what supports it. The model (A) and past timings (B) aren't part of it. *Domain 4: Workflow Design and Integration. Read:* [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/)

**4. D.** A case file shows the latest known state with its date, not the truth now (A). Ignoring it (B) or deleting it (C) throws away useful state. *Domain 4: Workflow Design and Integration. Read:* [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/)

**5. A, D.** Every run needs its trigger, its inputs and a named checker. Model settings (B) and chart style (C) don't govern the run. *Domain 4: Workflow Design and Integration. Read:* [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/)

**6. C.** A job should check its inputs and stop rather than guess. Running twice (A) or later with a review of the output (B) still doesn't check the input, and last week's file (D) gives wrong figures. *Domain 4: Workflow Design and Integration. Read:* [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/)

**7. B.** Clear, repeated, checkable work fits an agent that runs on its own. The others need a person's judgment or authority. *Domain 3: Capability, Model, and Context Selection. Read:* [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/)

**8. A.** Initiative needs its own limits. Accepting it (B) allows unasked outward action, and a model (C) or a weekly review (D) doesn't stop it. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**9. D.** In a shared room, the knowledge owner approves before the change. A skips the owner, B asks for approval only after the change is made, and C hands the decision to the model. *Domain 5: Configuration and Knowledge Management. Read:* [9.6 The worker in a shared room](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/shared-room/)

**10. A.** A research job needs search, citations and a place to keep the work. A plain chat (B) and the model's knowledge (C) don't cite current sources, and a schedule (D) isn't needed for a one-off. *Domain 3: Capability, Model, and Context Selection. Read:* [9.7 One deliverable, from question to plan](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/one-deliverable/)

**11. B.** Say what runs and when, what it never does, and who still checks, by name. "Fully automated" (A) and "checks its own work" (D) promise more than the design does, and "it only drafts" (C) undersells it, so people redo work it already does. *Domain 4: Workflow Design and Integration. Read:* [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/)

**12. A.** A workflow outlasts its builder only if the next owner gets the essentials: their name as owner, where the instructions and knowledge live, what each run reads and makes, the checks and who does them, how to tell it failed, and one run watched together. B, C and D each give only part of that. *Domain 4: Workflow Design and Integration. Read:* [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/)

**13. C.** A failure check has to sit outside the run, because a run that fails quietly may send nothing at all. An error email (A) and the worker's own line (B) depend on the run working, and waiting for a wrong payment (D) is too late. *Domain 4: Workflow Design and Integration. Read:* [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/)

**14. B.** A run nobody watches still needs a named person who checks it, so a job with no reviewer is paused until it has one. Leaving it on (A) piles up reports nobody has read, a run that merges its own branch (C) removes the check, and the worker comparing its own reports (D) is not a person's review. *Domain 4: Workflow Design and Integration. Read:* [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 21 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, check that **Current Branch** shows **main**. Then open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md`, the run reviews and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-21: recurring work` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/delegation-map.md`, with a baseline
- [ ] `work/jobs/` with both job sheets and their checks, committed and pushed before the runs (on the free route, committed), and `work/case-file.md`
- [ ] `work/runs/` with one run of each job and its review (ChatGPT's optional)
- [ ] `work/initiative.md` and `work/note-for-the-team.md`
- [ ] `work/get-paid-faster-plan.md`
- [ ] `work/role-contract.md` (Draft 8)
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] **Checked:** the Monday report's control totals compared with your step 09 figures, PAY-9043 found unapplied in the case file, and every figure and quoted source in the plan checked by you
- [ ] `NOTES.md`: how you started the payment check and, for a cloud run, whether the Monday task stays on or is paused, and why, and how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] `NOTES.md`: the prompts you wrote yourself for this step
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Chapter 9: Work That Runs Without You](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 8 and 11

---

[← Step 20: Context, Memory, Knowledge and State](../step-20-knowledge-and-state/) · [Roadmap](../README.md#roadmap) · [Step 22: Governance and Responsible Use →](../step-22-governance/)
