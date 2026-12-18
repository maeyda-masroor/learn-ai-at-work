# Class 11: Work that runs without you, and governance

**Steps:** [Step 21](../../step-21-recurring-work/README.md), [Step 22](../../step-22-governance/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** Rosa doesn't want to remember the Monday report, nor work nobody looks at. Then the bank asks how Copperleaf uses AI with customer data, and Amira wants a policy she can send.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Every prompt you need today is below, copied from the steps; the step READMEs stay the reference for reading, home work and anything this page doesn't cover.

**Before class: read in the book** (at home, so class time goes on the job). Read the must-read lesson for each step; it is what today's work uses. Leave each chapter's *Check yourself* round until after class.

- **Step 21:** [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/), the one lesson to read first. If you have time, also: [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/), [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/), [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/), [9.6 The worker in a shared room](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/shared-room/), [9.7 One deliverable, from question to plan](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/one-deliverable/), [9.5 Set up the recurring run in your own app](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/both-ai-vendors/).
- **Step 22:** [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/), the one lesson to read first. If you have time, also: [10.1 Should it do this, and who does it affect?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/appropriate-use/), [10.3 Ownership, approval and takedown of knowledge](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/ownership-and-takedown/), [10.4 Before it leaves: who signs, and who can open it](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/), [10.5 The first hour, the policy and the record](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/organizational-policy/), [10.6 Carry out the policy in your own app](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/both-ai-vendors/).

**Have open.** Your Claude project, your cloud project, GitHub Desktop.

**Files you'll use today:**

- `step-21-recurring-work/work/my-checks.md`
- `step-20-knowledge-and-state/work/role-contract.md`
- `step-21-recurring-work/work/delegation-map.md`
- `step-21-recurring-work/work/jobs`
- `step-21-recurring-work/work/inbox`
- `step-21-recurring-work/work/jobs/monday-report.md`
- `step-21-recurring-work/work/runs/monday-report`
- `step-22-governance/work/my-checks.md`
- `step-21-recurring-work/work/role-contract.md`
- `step-22-governance/work/governance-record.md`
- `copperleaf/customers.csv`
- `step-22-governance/work/de-identified/customers-for-analysis.csv`
- `step-22-governance/work/de-identify-check.md`

**What you'll make** (some of it is finished at home):

*Step 21: Work That Runs Without You*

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

*Step 22: Governance and Responsible Use*

- `work/governance-record.md`: uses rated, data rules, knowledge owners and takedown, sign-off points, the first-hour plan, and when to re-check
- `work/de-identified/customers-for-analysis.csv`: a copy of the customer list prepared for analysis as the policy requires, and `work/de-identify-check.md`
- `work/ai-policy-for-the-bank.md`: a one-page AI policy for Amira to send the bank
- `work/settings-check.md`: the settings in each app that carry out the policy, and what no setting does
- `work/role-contract.md`: version 9, pointing to the Governance Record
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: the prompts you wrote, and how the apps compared (if you did the optional ChatGPT part)
- `work/checker-de-identified.md`: the work-checker skill's report comparing the new file with the original, unedited, with Claude's review beside it

## The plan for the 3 hours

| Start | Do | Where | Done when |
| --- | --- | --- | --- |
| 0:00 | Concept talk: recurring work, and responsible use | — | — |
| 0:15 | Who does each step; design the two jobs; checks first, pushed; run the Monday report; trigger the payment check | Step 21, instructions 1 to 6 | The report's totals match step 09's corrected figures |
| 1:45 | Rate six uses; what data may go in; prepare sensitive data; the first hour | Step 22, instructions 1 to 4 and 7 | The de-identified file is clean |
| 2:50 | Commit | Keep it | Pushed |

## Today, step by step

### Step 21: Work That Runs Without You

Today: instructions 1, 2, 3, 4, 5, 6, in this order. The [step itself](../../step-21-recurring-work/README.md) has the reading, the full **Check it** list and everything for home.

> 🛠️ **Work with the [Panaversity AI Method](../../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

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

**5. Set up and run the Monday report.** *Cloud run only: on the free route, run the job by hand and review it against its checks.* This job belongs in your cloud project, `learn-ai-at-work-cloud`, which you set up in [step 7](../../step-07-overnight-client-job/README.md): there it runs at 7:00 on Monday whether your computer is on or off. Read [9.5](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/both-ai-vendors/), then write a prompt for the cloud project's main chat that asks for a scheduled task. Start your request the way step 7's prompt starts, so that the task is created inside the project. Your prompt works if the task shows in the cloud project (click the **+** icon and select **Scheduled**) as running every Monday at 7:00, its instruction sends the run to `work/jobs/monday-report.md` before anything else and names the as-of date, the result lands in `work/runs/monday-report/`, and the run saves its work on a new branch and leaves `main` alone.

<details>
<summary>Compare with an example prompt</summary>

```text
Create a project task that runs every Monday at 7:00, with exactly the instructions below.

Read step-21-recurring-work/work/jobs/monday-report.md first, and do that job exactly as it is written, as of Monday 2 November 2026. Save the result in step-21-recurring-work/work/runs/monday-report/ and write back to the case file as the job sheet says. Then commit your work to a new branch and push that branch. Don't push to main, don't merge, and don't open a pull request.
```

</details>

Then run it once and bring it home:

1. Open the task and click **Run now** if the app offers it, or wait for Monday.
2. When the run has finished, review its branch in GitHub Desktop as you did in step 7: **Fetch origin**, choose the run's branch under **Current Branch**, and read its **History** ([Finding things in the apps](../../step-00-readiness-check/README.md#a-job-that-runs-while-your-computer-is-off-a-cloud-session-and-its-branch) repeats the clicks).
3. On the branch, review the run against the checks in its job sheet. Start with the control totals: ask a thread to use the [work-checker skill](../../docs/work-checker.md) to run `figures` command on the report against the figures you checked in step 09 after the Riverside correction, and look into each exception. They must match to the cent, because the case file holds Ben's confirmation. You don't recompute anything you checked there. Ask Claude to save your review, in your words, beside the run, and `Log:` the comparison.
4. When the checks pass, commit your review on the branch, switch to **main**, and merge the branch into it.

*Cloud run only.* Last, decide whether the task stays on. Left on, it pushes a new branch to your fork every Monday, and a run nobody reviews is exactly what Rosa fears. Keep it on only if you will review each run; otherwise pause it ([Finding things in the apps](../../step-00-readiness-check/README.md#a-scheduled-task) shows where). Instruction 11 records your decision in `NOTES.md`.

**6. Trigger the payment check.** Create `work/inbox/payments-2026-11-03.csv` in your folder with this content (a payment that arrived on Tuesday), using any text editor or by asking Claude in your `learn-ai-at-work` project:

```text
payment_id,date_received,payer_name,amount,reference,method
PAY-9043,2026-11-03,Harbour Line Hotels,1414.76,HARBOURLINE OCT,Bank transfer
```

*Cloud run only.* For a worker in the cloud, the payment arrives when the file reaches your fork. In GitHub Desktop, commit it with the summary `step-21: a payment arrives` and click **Push origin**. This also pushes the Monday run you merged, so the payment check reads the case file as the Monday run left it.

A scheduled task in your project starts at a set time, not when a file arrives on your fork. If your app can start a job when a file arrives, let it. If not, start the job by hand (instruction 11 records how you started it): the book notes that not every app has every trigger. To start it by hand, write a request for the cloud project's main chat. Your request works if a new thread does the job in `work/jobs/unmatched-payment-check.md` for the new file and nothing more, saves the result in `work/runs/payment-check/`, and ends with the same sentence about the branch as instruction 5.

The payer's name doesn't match the customer list exactly and the reference isn't an invoice number: what should it do? Review the run against its checks, and test the edge yourself: open the case file and press Ctrl+F for `PAY-9043`. It should be listed as proposed with its evidence, or as unallocated for Ben, and never as applied. `Log:` what you found. For a cloud run, first review the run's branch as you did for the Monday report; when the checks pass, commit your review on the branch and merge the branch into `main`.

### Step 22: Governance and Responsible Use

Today: instructions 1, 2, 3, 4, 7, in this order. The [step itself](../../step-22-governance/README.md) has the reading, the full **Check it** list and everything for home.

> 🛠️ **Work with the [Panaversity AI Method](../../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold nine rules, so your prompts don't need to repeat them. One matters most here: anything for someone outside Copperleaf comes with a fact-check list (rule 6). Log every check as you go: type `Log:` in your Step 22 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 22 thread, its log, and bring the living documents forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 22". In it, create step-22-governance/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy step-21-recurring-work/work/role-contract.md, authority-envelope.md and the ksor folder to step-22-governance/work/, unchanged.
```

Open the thread. Write and paste every prompt below there, unless the step says otherwise.

**2. Rate six proposed uses.** Write a prompt for a "Uses" section in `work/governance-record.md` that rates these six proposed uses with chapter 10.1: (1) drafting the weekly reminder list; (2) deciding which accounts go on hold; (3) scoring customers' creditworthiness from their payment history to set new credit limits; (4) summarising customer emails for Ben; (5) replying directly to customers' payment questions; (6) ranking which overdue customers to chase first. Your prompt works if every rating has its deciding factor, every "with review" names the human check, and each use says who its output affects, including anyone left out.

<details>
<summary>Compare with an example prompt</summary>

```text
Using chapter 10.1 of The AI Agent Factory, start step-22-governance/work/governance-record.md with a section "Uses". Rate each of these proposed uses of the Receivables Worker as appropriate, appropriate with review, or inappropriate, with the five screens, the deciding factor and, for "with review", the human check:
1. Drafting the weekly reminder list.
2. Deciding which accounts go on hold.
3. Scoring customers' creditworthiness from their payment history, to set new credit limits.
4. Summarising customer emails for Ben.
5. Replying directly to customers' payment questions.
6. Ranking which overdue customers to chase first.
Also say, for each, who the output affects, including anyone a list leaves out.
```

</details>

Then check the ratings against the vendors' own rules. Ask Claude to quote, from [Anthropic's Usage Policy](https://www.anthropic.com/legal/aup) and [OpenAI's usage policies](https://openai.com/policies/usage-policies/), every sentence about decisions that affect people's or businesses' access to credit or services, with the link. Open each page and find each sentence with Ctrl+F (Cmd+F on a Mac); a sentence you can't find doesn't count. Then decide: which of the six uses do they touch? Change any rating you now disagree with, tell Claude why, and ask it to note your words in the record. `Log:` what you found.

**3. What data may go in.** Write a prompt for a "Data" section, using chapter 10.2 and Copperleaf's policy section 10. Your prompt works if the section settles what the weekly run needs, what must never go in, and which routes in are approved for which data, and by whom.

<details>
<summary>Compare with an example prompt</summary>

```text
Add a section "Data" to governance-record.md, using chapter 10.2 and Copperleaf's policy section 10: for the weekly run, what data the job actually needs, what it doesn't, what must never go in (bank details), and how contact details are handled (10.2). For each route in (upload to a project, a connector, pasting into a chat), say whether it is approved for that data, and who approves.
```

</details>

**4. Prepare sensitive data for analysis.** Imagine Rosa wants an analysis of payment behaviour, and Copperleaf's tools are not approved for contact details. Write a prompt for `work/de-identified/customers-for-analysis.csv`, made from `copperleaf/customers.csv`, and for `work/de-identify-check.md`. Your prompt works if the new file keeps only what the analysis needs, contains no names or contact details, leaves the original unchanged, and the check note gives the policy reason for each removal.

<details>
<summary>Compare with an example prompt</summary>

```text
Make step-22-governance/work/de-identified/customers-for-analysis.csv from copperleaf/customers.csv: keep customer_id, type, credit_limit, payment_terms_days and account_status; remove name, contact_role and contact_email. Don't change the original. Then write step-22-governance/work/de-identify-check.md: what you removed and why (policy 10.2), and whether the analysis can still be done with customer_id alone.
```

</details>

Check it with two tools, not by reading every row. Control totals: ask the thread to use the [work-checker skill](../../docs/work-checker.md) to `compare` the new file with `copperleaf/customers.csv` on `customer_id` and to `inspect` the new file, saved as `work/checker-de-identified.md`, with its review beside it. No customer may be only in one file, and the new file's columns must be only the ones the analysis needs. The edge: open the new file and press Ctrl+F for `@` and for two customer names, such as `Harbourline` and `Westgate`; none should be found. Then open `customers.csv` and confirm the names and emails are still there (the original is unchanged). `Log:` all three.

**7. The first hour.** Add a section "The first hour" (10.5): the five steps if a customer's bank details were pasted into an AI chat by mistake, who is told, and how you'd tell a policy gap from a training gap or a lapse.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] The report's totals match step 09's corrected figures
- [ ] The de-identified file is clean
- [ ] Step 21: the checks were committed and pushed before the runs.
- [ ] Step 21: the payment check didn't allocate PAY-9043.
- [ ] Step 22: the de-identified file has every row and no `@` or customer name.
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** First ask the work-checker skill to check each step you worked on (`Use the work-checker skill to check my step NN before I commit.`); anything it lists that you finish at home is fine. Then review **Changes** in GitHub Desktop, make one commit for today's work, naming the steps in its summary, and push. Work you finish at home is committed when it is done.

## Home work after class 11

Do it in the **chat tab** of Claude Desktop, in your project, with the two skills you installed in Step 00. Each prompt below is exact: copy it as it is.

**1. Finish the work.** Step 21: instructions 8 to 11. Step 22: instructions 8 to 11 and **capstone checkpoint 2** (list the gaps, about 30 minutes).

**2. The book's Check yourself round,** on your own in the book, with no AI. Write your score for each exam domain in the step's `NOTES.md`: [step 21](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/check-yourself/), [step 22](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/check-yourself/).

**3. Practice questions.** Each is shown one at a time; answer first, then Claude tells you if you were right, explains why, and answers your questions.

```text
Practice questions for class 11.
```

Want more? The book's own lesson quizzes for the same steps:

```text
Use the practice-questions skill for the book's questions for step 21.
Use the practice-questions skill for the book's questions for step 22.
```

**4. Your notes and reflection.** Fill in each step's `NOTES.md` (layout in [the notes template](../notes-template.md)), ending with your reflection: what you learned, what was hard and how you got past it, and what you will learn next on your own.

**5. Check each step before you commit it.** Run this for each step, fix what it lists, then commit and push in GitHub Desktop:

```text
Use the work-checker skill to check my step 21 before I commit.
Use the work-checker skill to check my step 22 before I commit.
```

**6. Read for the next class:** the must-read lessons listed under **Before class** on [class 12](class-12.md)'s page.
