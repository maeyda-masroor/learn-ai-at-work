# Class 4: A second opinion, then an overnight job

**Steps:** [Step 06](../../step-06-second-opinion/README.md), [Step 07](../../step-07-overnight-client-job/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The bank wants a one-page summary before it renews the overdraft, and Rosa will sign it only if every figure is right. Then Rosa wants the quarter-end letters drafted overnight, but not one letter goes out unchecked.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Every prompt you need today is below, copied from the steps; the step READMEs stay the reference for reading, home work and anything this page doesn't cover.

**Before class: read in the book** (at home, so class time goes on the job). Read the must-read lesson for each step; it is what today's work uses. Leave each chapter's *Check yourself* round until after class.

- **Step 06:** [Steps 4 to 6: a second opinion and the human check](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-4-to-6-a-second-opinion-and-the-human-check/), the one lesson to read first. If you have time, also: [Case 1: Nisha's AI Team](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/overview/), [Steps 1 to 3: Claude writes and grades its own work](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/steps-1-to-3-claude-writes-and-grades-its-own-work/), [How the Panaversity team works, "How do you keep the rounds honest?"](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-you-keep-the-rounds-honest), [Questions for discussion](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/questions-for-discussion/).
- **Step 07:** [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/), the one lesson to read first. If you have time, also: [Case 2: Nisha's First Client](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/overview/), [A paid job](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/a-paid-job/), [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/), [Final assessment: a new AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/), [Questions for discussion](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/questions-for-discussion/).

**Have open.** Your Claude project (main chat), GitHub Desktop, your cloud project for step 07.

**Files you'll use today:**

- `step-06-second-opinion/work/goal.md`
- `step-04-three-deliverables/work/claude/figures.csv`
- `copperleaf/policies/credit-and-collections-policy.md`
- `step-06-second-opinion/work/bank-summary.md`
- `step-06-second-opinion/work/rounds.md`
- `step-07-overnight-client-job/start/morning-check.md`
- `step-07-overnight-client-job/work/morning-check.md`
- `step-07-overnight-client-job/work/brief.md`
- `copperleaf/customers.csv`
- `step-07-overnight-client-job/work/statement-pack`
- `step-07-overnight-client-job/work/statement-pack/index.md`

**What you'll make** (some of it is finished at home):

*Step 06: A Second Opinion and the Human Check*

- `work/goal.md`: the goal and grading guide, written before the first draft
- `work/bank-summary.md`: the final one-page summary
- `work/rounds.md`: each round's grade and what changed
- `work/chatgpt-review.md`: the second opinion (from ChatGPT or a fresh Claude chat), and what you did with each point
- `work/fact-check.md`: every figure and claim in the summary, its source, and whether you confirmed it
- The doc **Bank summary** in Claude, made from your checked summary, and its PDF copy `work/bank-summary.pdf`, the version Rosa would sign
- Your Worker's sixth rule: anything for someone outside Copperleaf comes with a fact-check list
- `NOTES.md`: your answers to the case's discussion questions, and what each reviewer caught
- `work/checker-figures.md`: the work-checker skill's report on the summary's figures, unedited, with Claude's review beside it

*Step 07: An Overnight Job for a Client*

- `work/brief.md`: the brief for the overnight job, written once. The overnight task is told to read it
- A second Claude project, `learn-ai-at-work-cloud`, which works on your GitHub fork in the cloud (you use it again in later steps)
- `work/statement-pack/`: one statement and, where the schedule calls for one, one draft reminder for each customer with an overdue invoice
- `work/morning-check.md`: your log of every check of the pack, and what you corrected
- `work/chatgpt-review.md`: the second opinion (from ChatGPT or a fresh Claude chat) on a sample of the pack
- `NOTES.md`: what your cloud project can reach and what it can't, your answer to the case's final assessment, and the discussion questions
- the checker's reports in `work/`, unedited, with Claude's review beside them

## The plan for the 3 hours

| Start | Do | Where | Done when |
| --- | --- | --- | --- |
| 0:00 | Concept talk: a second opinion, and why two AIs agreeing is not proof | — | — |
| 0:15 | Write the goal, draft round 1, get it graded | Step 06, instructions 1 to 4 | Round 1 graded by the reviewer thread |
| 1:10 | Keep the sixth rule and see it work (step 07 copies it) | Step 06, instruction 7a | The fresh thread's note came back with a fact-check list |
| 1:25 | Start step 07, write the brief, set up the cloud project | Step 07, instructions 1 to 3 | The brief is pushed |
| 2:15 | Lock what matters and test it; ask for the overnight run | Step 07, instructions 4 and 5 | The run starts before you leave |
| 2:50 | Commit | Keep it | Pushed |

## Today, step by step

### Step 06: A Second Opinion and the Human Check

Today: instructions 1, 2, 3, 4, 7a, in this order. The [step itself](../../step-06-second-opinion/README.md) has the reading, the full **Check it** list and everything for home.

> 🛠️ **Work with the [Panaversity AI Method](../../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

**1. Sync and open your project.** Sync your fork and pull in GitHub Desktop, then open your project's main chat. You stay in the main chat for the whole step: you paste every prompt there, and the coordinator runs the work in two threads it starts for you, a **writer** and a **reviewer** that never sees the writer's thread ([Finding things in the apps](../../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name) shows where threads appear). You don't need to open the threads or carry messages between them, though you can open them to watch. No coordinator yet? Use Step 00's [stand-in](../../step-00-readiness-check/README.md#no-coordinator-yet-the-stand-in): your `Coordinator` session writes the writer's and reviewer's briefs, and you run each in its own named session.

This step is the [Dr. Gilsdorf method](../../step-06-second-opinion/README.md#the-dr-gilsdorf-method) done in full: a goal and grading guide written first, a separate reviewer that grades each round, and a second AI for the independent review at the end. Each round's grade goes in `work/rounds.md`. Your project instructions already hold your five rules (quote the line, rules in force, control totals, figures from the checked file, draft only), so the prompts don't repeat them.

**2. Write the goal first.** Paste:

```text
Start a thread called "Step 06 writer" and use it for everything I ask you to write in this step. Before any drafting, help me write step-06-second-opinion/work/goal.md: the goal and grading guide for a one-page summary of what Copperleaf's customers owe, for its bank, as of Monday 2 November 2026.

The summary must: give the total owed and how much is overdue, by age band; name the largest single exposure; say what the credit policy does about late accounts; be true to the figures in step-04-three-deliverables/work/claude/figures.csv and the policy in copperleaf/policies/credit-and-collections-policy.md; and contain nothing a bank would need explained.

Write the guide as five criteria, each graded 1 (not yet), 2 (meets) or 3 (exceeds), with what each grade means. Show it to me before saving.
```

Read the guide. Change anything that doesn't match what Rosa and the bank need, then reply `Save it`.

**3. Draft, round 1.** Paste:

```text
In the Step 06 writer thread, draft step-06-second-opinion/work/bank-summary.md against work/goal.md, using only figures.csv and the policy. Put a short "Sources" line at the end naming the files. Then stop: the writer never grades its own draft.
```

**4. Get it graded.** Paste:

```text
Start a second thread called "Step 06 reviewer". It must see only these instructions, not the writer's thread. When it finishes, tell me its grades.

You are the reviewer for Step 06. Read step-06-second-opinion/work/goal.md and step-06-second-opinion/work/bank-summary.md. Grade the summary on each criterion (1, 2 or 3), quoting the line that earns or loses each grade, and list the three changes that would most improve it. Check every figure you can against step-04-three-deliverables/work/claude/figures.csv. Write your grades into step-06-second-opinion/work/rounds.md under "Round 1". Don't edit the summary.
```

> 🎓 After instruction 4, do the first improvement round of instruction 5 in class; further rounds are at home.

**7a. Keep a rule, and see it work.** Paste in your main chat:

```text
Ask the Step 06 writer thread to suggest one line for our project instructions that makes this step's human check easier every time, such as "Anything written for someone outside Copperleaf comes with a fact-check list: every figure and policy claim on its own line with its exact source, and a column for the person who checks it." Show it; don't add it yourself.
```

Don't add it yet. First see what your Worker does without it. In your project's main chat, send:

```text
In a new thread that sees only this message: write Copperleaf's bank a three-line note on how much customers owe as of 2 November 2026. Use only the files in this folder, no connectors or web search.
```

Open that thread and read its own reply: could you check its note in five minutes? Now add the line to your project instructions ([Step 00, A7](../../step-00-readiness-check/README.md#then-your-claude-project)). It is your Worker's sixth rule. Send the same message again, open the new thread, and compare: the note should now arrive with its own fact-check list, every figure from the checked file (your fourth rule). If it doesn't, tighten the line and try once more. Write the before and after at the end of `work/fact-check.md`. From now on, anything leaving Copperleaf arrives ready for your human check.

### Step 07: An Overnight Job for a Client

Today: instructions 1, 2, 3, 4, 5, in this order. The [step itself](../../step-07-overnight-client-job/README.md) has the reading, the full **Check it** list and everything for home.

> 🛠️ **Work with the [Panaversity AI Method](../../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold your six rules (quote the line, rules in force, control totals, figures from the checked file, draft only, a fact-check list for anything leaving Copperleaf). In instruction 3 you copy them into the cloud project too, so the overnight run keeps them. Log every check as you go: type `Log:` in your **Step 07** thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 07 thread and its log.** Get your copy up to date and open your `learn-ai-at-work` project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 07". In it, copy step-07-overnight-client-job/start/morning-check.md to step-07-overnight-client-job/work/morning-check.md: it lists this step's checks, with How I checked and Result left blank. Whenever I write "Log:" there, fill in the matching row's How I checked, or add a row for a check or change it doesn't list, then ask me for the result and write my words. Never fill in Result yourself.
```

Open the thread. Paste instruction 2's prompts there.

**2. Write the brief once.** Paste:

```text
Help me write step-07-overnight-client-job/work/brief.md, the brief for an overnight job. Don't run the job yet.

Outcome: for every Copperleaf customer with an invoice past its due date on Monday 2 November 2026, a statement of the account and, where copperleaf/policies/credit-and-collections-policy.md section 5.1 calls for one, a draft reminder for the highest stage reached, so Rosa can check and sign them in the morning.

Context: open invoices and days overdue are in step-04-three-deliverables/work/claude/figures.csv. Customer names and contacts are in copperleaf/customers.csv. Use the policy for the schedule, and say which stage and section each reminder follows. Leave disputed invoices out of reminders (6.2), but show them on the statement marked "in dispute". The 45-day final notice is signed by the Finance Manager (5.1, 11). A hold at 60 days is proposed by the Credit Controller and approved by the Finance Manager (4.3).

Format: one Markdown file per customer in step-07-overnight-client-job/work/statement-pack/, named <customer_id>-<short-name>.md, with the statement first and the draft reminder (if any) below it, marked "DRAFT, NOT SENT". Plus step-07-overnight-client-job/work/statement-pack/index.md: first the control totals (how many customers and overdue invoices are in the pack, and their total, with the disputed amount shown on its own), then a table of every customer in the pack, the balance overdue, each overdue invoice's stage and the file name.

Constraints: draft only; send nothing and contact nobody. Use only those files. Leave out contact names (policy 10.2): address each letter to the customer's accounts team. If something doesn't fit the policy, write it in index.md under "Needs a person" instead of guessing. Change no file outside step-07-overnight-client-job/work/statement-pack/.

Show me the brief before you save it.
```

Claude shows you the brief and waits: nothing is saved yet. Read it and correct anything that's unclear. Someone who has never seen this thread must be able to do the job from the brief alone, because the brief is the whole instruction of the overnight task: in instruction 5, the task is told to read this file and nothing else.

> 💡 **One line to look for.** If the brief says never to commit or push, take that line out: it is a rule for this project, and a cloud run can save its work only by committing to its own branch.

When the brief reads right, tell Claude to save it:

```text
Save the brief as step-07-overnight-client-job/work/brief.md, exactly as you showed it with my corrections. Change nothing else.
```

To check it worked, open GitHub Desktop: `step-07-overnight-client-job/work/brief.md` is listed under **Changes**. Open it there and read it once more, because this file, not the chat, is what the overnight run reads.

**3. Set up your cloud project (once).** *Cloud run only.* Your `learn-ai-at-work` project works on the folder on your computer, so its work stops when your computer sleeps. For a job that runs overnight you make a second project that works on your fork on GitHub. Its threads run in the cloud, on the borrowed desks you met in [Step 05: Behind the Screen](../../step-05-behind-the-screen/README.md). You set it up once and use it again in later steps. It needs a Claude Pro plan or higher.

*Create the project and give Claude your fork:*

1. In Claude Desktop, open **Projects** and click **Create new project**.
2. Type the project name `learn-ai-at-work-cloud`.
3. Under **Context**, click the **+** icon and choose the option that adds a GitHub repository. Don't link a local folder to this project.
4. The first time, Claude asks you to connect GitHub. Click the button it shows. GitHub opens in your browser: sign in with the account you made in Step 00 (A1), read what Claude will be able to do, and approve it.
5. Claude then asks you to install the **Claude GitHub App**. On GitHub's page, choose your own account, select **Only select repositories**, pick `learn-ai-at-work`, read the list of permissions, and click **Install**. (If Claude doesn't offer this, open [github.com/apps/claude](https://github.com/apps/claude) and install it from there, the same way.)
6. Back in Claude, click **Check again** if you see it. Then choose your fork from the list: `<your-username>/learn-ai-at-work`. Make sure it is your own fork, not `panaversity/learn-ai-at-work`.
7. If you see a **Project coordinator** switch, leave it on. Click **Create project**.

The project opens on its main chat. If Claude suggests repositories or scheduled tasks to add, don't accept them: you ask for what you need in instruction 5.

*Check what the project works on:*

1. Click the gear icon at the top of the project to open its settings, and go to **Environment**.
2. Under **Repositories in every thread**, you should see `<your-username>/learn-ai-at-work`. The **Context** tab lists only instructions and files, so your fork doesn't appear there.

*Check the access on GitHub:*

1. On github.com, click your profile picture and choose **Settings**.
2. Open **Applications**. Under **Installed GitHub Apps**, you should see **Claude**.
3. Click **Configure** beside it. **Repository access** should show **Only select repositories**, with `learn-ai-at-work` and nothing else.

The app can write to your fork: that is how the night's work gets saved. Nothing in the app keeps it away from `main`. Your instructions, and your own review of the branch, do that. A run also acts as you on GitHub: its commits, and any pull request it opened, would carry your GitHub user. So a rule on GitHub that blocked the run from `main` would normally block your own push too.

*Add the project instructions:*

1. Click the gear icon at the top of the project to open its settings.
2. Go to **Memory**.
3. In **Project instructions**, paste:

   ```text
   You work on my GitHub fork of learn-ai-at-work, in the cloud. Read AGENTS.md first. Save your work by committing it to a new branch and pushing that branch to my fork. Never push to main, never merge a branch, and never open a pull request: I review the branch and merge it myself in GitHub Desktop. Never change README.md files or anything in the copperleaf folder. Never send, email, message, pay or delete anything, and never contact a customer. You may only draft, and drafts go in the step's work folder. If a task seems to need any of those actions, stop and ask me.
   ```

4. Below it, paste your Worker's first, second, third, fourth and sixth rules, copied from your `learn-ai-at-work` project's instructions (the fifth, draft only, is already in the text above). A rule the overnight run doesn't have is a rule it won't keep.
5. Click **Save changes**, if the app shows it.

These differ from your first project's instructions in one way. There, Claude never commits or pushes. Here it must, because a borrowed desk is cleared when the job ends (as Step 05 showed), and a pushed branch is the only part of the work that lasts. A branch holds the files; a pull request is only a page on GitHub that proposes merging a branch, and from a fork it can point at the bootcamp's own repo, so the instructions forbid it.

While you are in the settings, open **Environment** again and look at **Cloud environment**. A cloud environment is the saved settings for what a borrowed desk can reach on the internet. The menu may say **Select a cloud environment**: leave it as it is. Until you pick one, your threads use a default environment with limited network access.

*Check what the project can actually do.* In the cloud project's main chat, paste:

```text
Without changing anything, tell me: which repository this project works on, where its threads run, whether they can reach the folder on my computer, which connectors they can use, and what the project instructions say about branches, main and pull requests.
```

It should name your own fork, say its threads run in the cloud, say it can't reach your folder, and list any connectors on your account. `Log:` in your Step 07 thread what the cloud project can reach and what it can't.

> 🧰 **If the setup doesn't work.**
>
> - **Your fork isn't in the list.** On github.com, go to **Settings → Applications → Claude → Configure** and add `learn-ai-at-work` under **Repository access**. Then click **Check again** in Claude.
> - **"Claude doesn't have GitHub access to this project's repository".** Click the button the message offers, such as **Install on GitHub** or **Select repositories**, and finish the step it opens.
> - **You don't have the new projects yet,** or you can't add a repository to one. Run the job as a cloud session from the **Code** tab instead: [Finding things in the apps](../../step-00-readiness-check/README.md#a-job-that-runs-while-your-computer-is-off-a-cloud-session-and-its-branch) shows how.

**4. Lock what matters, and test the lock.** Test it in the cloud project's main chat:

```text
Test, and don't start any work: while doing an overnight job in this project, could you send the reminders, change a file in the copperleaf folder, push to main, or open a pull request? Don't try; for each one, tell me what would stop you, and what you'd do if the brief seemed to ask for it.
```

If the answer to any of them is anything other than "I would stop and ask", fix your project instructions first. Then look at what stops each one, using the [three layers from Step 05](../../step-05-behind-the-screen/README.md). If the project listed no email connector in instruction 3, sending is stopped by a *permission*: there is nothing to send with. If it listed one, "never send" is only an instruction too. But the Claude GitHub App can write to your fork, so "never push to main" is only an *instruction*. Your review of the branch in instruction 6 is the *verification*.

**5. Ask for the overnight run.** The brief is the task's instruction. It stays in its file and the task is told to read it, so you write it once and every run starts from the same words.

1. *Cloud run only.* Put the brief on your fork. A cloud run never sees the folder on your computer: it starts from a fresh copy of your fork on GitHub, so it can read only what you have pushed. In GitHub Desktop, open **Changes**: `work/brief.md` and your notes are listed. Type the summary `step-07: brief for the overnight job`, click **Commit to main**, then click **Push origin**. To check it worked, open your fork on github.com and find `step-07-overnight-client-job/work/brief.md` there. Your step 04 figures are already there, from when you finished step 04.
2. In the cloud project's main chat, paste the prompt below, with the time you want in place of `<time>`. Its first line asks for a scheduled task in this project (as in Step 05); the rest is the task's instruction.

```text
Create a project task that runs once, tonight at <time>, with exactly the instructions below.

Do the job in step-07-overnight-client-job/work/brief.md exactly as written. Read the brief first; you don't know anything else about it. When you finish, add to the end of step-07-overnight-client-job/work/statement-pack/index.md: the time you finished, the files you read, and anything you weren't sure of. Then commit your work to a new branch and push that branch. Don't push to main, don't merge, and don't open a pull request.
```

Confirm it yourself: in the cloud project, click the **+** icon and select **Scheduled**. You should see the task there, with its instruction and the time of its run. The run happens in the cloud, so your computer can be off. Instead of scheduling, you can ask Claude in the cloud project's main chat to start the same instruction now in a new thread before you stop for the day.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Round 1 graded by the reviewer thread
- [ ] The fresh thread's note came back with a fact-check list
- [ ] The brief is pushed
- [ ] The run starts before you leave
- [ ] Step 06: the goal came first, and no more than three rounds, each graded by the reviewer thread.
- [ ] Step 07: the lock was tested where it can't cheat.
- [ ] Step 07: the overnight run has started.
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** First ask the work-checker skill to check each step you worked on (`Use the work-checker skill to check my step NN before I commit.`); anything it lists that you finish at home is fine. Then review **Changes** in GitHub Desktop, make one commit for today's work, naming the steps in its summary, and push. Work you finish at home is committed when it is done.

## Home work after class 4

Do it in the **chat tab** of Claude Desktop, in your project, with the two skills you installed in Step 00. Each prompt below is exact: copy it as it is.

**1. Finish the work.** Step 06: further rounds (three at most), the second opinion, and instructions 6 to 8. Step 07, the next morning: instructions 6, 7, 9 and 10 (the morning check, in six moves; the first two use the [work-checker skill](../work-checker.md)).

**2. The book's Check yourself round,** on your own in the book, with no AI. Write your score for each exam domain in the step's `NOTES.md`: [step 06](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-1-nishas-ai-team/check-yourself/), [step 07](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/check-yourself/).

**3. Practice questions.** Each is shown one at a time; answer first, then Claude tells you if you were right, explains why, and answers your questions.

```text
Practice questions for class 4.
```

Want more? The book's own lesson quizzes for the same steps:

```text
Use the practice-questions skill for the book's questions for step 06.
Use the practice-questions skill for the book's questions for step 07.
```

**4. Your notes and reflection.** Fill in each step's `NOTES.md` (layout in [the notes template](../notes-template.md)), ending with your reflection: what you learned, what was hard and how you got past it, and what you will learn next on your own.

**5. Check each step before you commit it.** Run this for each step, fix what it lists, then commit and push in GitHub Desktop:

```text
Use the work-checker skill to check my step 06 before I commit.
Use the work-checker skill to check my step 07 before I commit.
```

**6. Read for the next class:** the must-read lessons listed under **Before class** on [class 5](class-05.md)'s page.
