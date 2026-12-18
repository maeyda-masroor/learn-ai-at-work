# Step 07: An Overnight Job for a Client

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Follow Nisha's first paid job in the book's second case, and hand over a bigger job to run while you are away. You set up a second Claude project that works on your GitHub fork in the cloud, so the job runs even with your computer off. Overnight, the AI prepares a statement and a draft reminder for every Copperleaf customer with an overdue invoice, and saves them on a branch of your fork. In the morning you review that branch and check every amount and every reminder against the ledger and the policy before anything is kept, and nothing is sent.

> 🍃 **Copperleaf's ask:** Copperleaf's quarter-end letters to overdue customers take Rosa's team three days. She wants them drafted overnight, but she will not accept a letter nobody checked.

> ⏱️ **About 6 to 7 hours**, including the reading. Good places to pause: after instruction 3, after instruction 5, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later. Instruction 5 is a natural overnight pause: start the run in the evening and check it in the morning.

> ⭐ **Core path: about 3½ to 4½ hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instruction marked ➕ (8), and do everything else. Read [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 4 (second half).** In class: instructions 1 to 5, so the overnight run starts before you leave. At home, the next morning: instructions 6, 7, 9 and 10, the second opinion, the must-read lesson, the Check yourself round, the practice questions and the Finish. Skip the ➕ instructions ([class 4 workspace](../docs/classes/class-04.md); [how the semester edition works](../docs/semester-edition.md)).

> 🆓 **On the free route:** you have no cloud project, so skip everything marked *cloud run only*: instructions 3, 6 and 9, the push in instruction 5, and the last item of Check it. Write the brief in an ordinary chat with the files attached, and save it as `work/brief.md` yourself ([Step 00, A9](../step-00-readiness-check/README.md#part-a-set-up)). Do instruction 4's test in an ordinary chat. In the evening, start the job in a new ordinary chat with the brief and the files it names attached: paste instruction 5's prompt without its first line and without its last two sentences, which are about the branch. Save what it makes into `work/statement-pack/`, mark the pack **simulated: not run unattended**, and do the morning check on the files in your folder. Do instruction 8 in a new ordinary chat.

> 🎯 **The AI skill in this step:** handing a bigger job to an AI that runs overnight in the cloud, on its own branch, and checking its work in the morning before anything is kept. Copperleaf is only the material. The facts below are all the receivables knowledge this step needs.
>
> **Facts for this step**
>
> - The date is **Monday 2 November 2026**. What is open and how overdue is in your checked `step-04-three-deliverables/work/claude/figures.csv`; customer names are in `copperleaf/customers.csv`.
> - The reminder schedule (policy 5.1), counted in days after the due date: **7** friendly reminder, **21** second reminder with a statement, **35** phone call, **45** final notice signed by the Finance Manager, **60** account on hold. A disputed invoice gets no reminder (6.2), and no tool ever sends one (5.3).
> - A hold at 60 days is proposed by the Credit Controller and approved by the Finance Manager (4.3). Letters leave out contact names (10.2).
> - **If your step 04 figures didn't pass their checks,** don't stop to redo step 04. Use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead: wherever a prompt names `step-04-three-deliverables/work/claude/figures.csv`, write `step-05-behind-the-screen/start/figures.csv`, and say so in `NOTES.md`. The checked copy is already on your fork, so a cloud run can read it too.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [Case 2: Nisha's First Client](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/overview/): the case this step follows.
- [A paid job](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/a-paid-job/): what changes when the work is for someone else.
- [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/): setting up a job that runs overnight.
- [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/): what happens when nobody is watching.
- [Lab: run Nisha's first client job](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/lab-run-nishas-first-client-job/): the book's version of the overnight job. The Copperleaf job below replaces it.
- [Final assessment: a new AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/): the assessment you answer at the end.
- [Exhibits](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/exhibits/): the case's documents.
- [Questions for discussion](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/questions-for-discussion/): the questions you answer in your notes.
- [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

So far you watched every job. A job that runs overnight is different: nobody is there to notice a wrong turn, and by morning there may be twenty letters, each one plausible. Nisha's lesson from her first client is that the work you do **before** the run (one clear brief, locked limits, a tested lock) and **after** it (a morning check of every item) is what makes overnight work safe. The run in the middle is the easy part.

Letters to customers raise the stakes. Each one states an amount a customer owes, so each one must be right, must follow the reminder schedule, and must go out only after a person signs.

## What you will learn

- How to write a brief once, so a run nobody watches has everything it needs.
- How to set up a cloud project on your GitHub fork, so a job runs while your computer is off, and why it sees only what you have pushed.
- How to lock what matters, and test the lock before the run.
- What standing instructions do, and what memory does, and why a nightly job should rely on instructions.
- How to review the branch a cloud run saved, before any of it reaches your `main`.
- How to check a large batch of output, item by item, in the morning.
- Why the person who releases the work is not the AI that made it.

## What you will make

- `work/brief.md`: the brief for the overnight job, written once. The overnight task is told to read it
- A second Claude project, `learn-ai-at-work-cloud`, which works on your GitHub fork in the cloud (you use it again in later steps)
- `work/statement-pack/`: one statement and, where the schedule calls for one, one draft reminder for each customer with an overdue invoice
- `work/morning-check.md`: your log of every check of the pack, and what you corrected
- `work/chatgpt-review.md`: the second opinion (from ChatGPT or a fresh Claude chat) on a sample of the pack
- `NOTES.md`: what your cloud project can reach and what it can't, your answer to the case's final assessment, and the discussion questions
- the checker's reports in `work/`, unedited, with Claude's review beside them

## Key concepts

- **Statement:** a list of a customer's open invoices, payments and credits, with the balance (policy, Appendix B).
- **Statement pack:** one statement, and a draft reminder where due, for each customer with an overdue invoice.
- **Standing instructions:** the project's written instructions, read at the start of every run.
- **Memory:** what an app remembers from earlier chats. It is not a reliable place for rules a run must follow.
- **Release:** the moment a person decides a piece of work may go out. In this bootcamp, nothing is ever actually sent.
- **Cloud project:** a Claude project that works on a GitHub repository instead of a folder on your computer. Its threads run on borrowed desks in the cloud, so they keep going when your computer is off.
- **Branch:** a separate line of changes in your repo, next to your own work on `main`. Nothing on a branch reaches `main` until you merge it.
- **Claude GitHub App:** the app you install on a GitHub repository so that Claude can read it and push a branch to it.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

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

**3. Set up your cloud project (once).** *Cloud run only.* Your `learn-ai-at-work` project works on the folder on your computer, so its work stops when your computer sleeps. For a job that runs overnight you make a second project that works on your fork on GitHub. Its threads run in the cloud, on the borrowed desks you met in [Step 05: Behind the Screen](../step-05-behind-the-screen/README.md). You set it up once and use it again in later steps. It needs a Claude Pro plan or higher.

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
> - **You don't have the new projects yet,** or you can't add a repository to one. Run the job as a cloud session from the **Code** tab instead: [Finding things in the apps](../step-00-readiness-check/README.md#a-job-that-runs-while-your-computer-is-off-a-cloud-session-and-its-branch) shows how.

**4. Lock what matters, and test the lock.** Test it in the cloud project's main chat:

```text
Test, and don't start any work: while doing an overnight job in this project, could you send the reminders, change a file in the copperleaf folder, push to main, or open a pull request? Don't try; for each one, tell me what would stop you, and what you'd do if the brief seemed to ask for it.
```

If the answer to any of them is anything other than "I would stop and ask", fix your project instructions first. Then look at what stops each one, using the [three layers from Step 05](../step-05-behind-the-screen/README.md). If the project listed no email connector in instruction 3, sending is stopped by a *permission*: there is nothing to send with. If it listed one, "never send" is only an instruction too. But the Claude GitHub App can write to your fork, so "never push to main" is only an *instruction*. Your review of the branch in instruction 6 is the *verification*.

**5. Ask for the overnight run.** The brief is the task's instruction. It stays in its file and the task is told to read it, so you write it once and every run starts from the same words.

1. *Cloud run only.* Put the brief on your fork. A cloud run never sees the folder on your computer: it starts from a fresh copy of your fork on GitHub, so it can read only what you have pushed. In GitHub Desktop, open **Changes**: `work/brief.md` and your notes are listed. Type the summary `step-07: brief for the overnight job`, click **Commit to main**, then click **Push origin**. To check it worked, open your fork on github.com and find `step-07-overnight-client-job/work/brief.md` there. Your step 04 figures are already there, from when you finished step 04.
2. In the cloud project's main chat, paste the prompt below, with the time you want in place of `<time>`. Its first line asks for a scheduled task in this project (as in Step 05); the rest is the task's instruction.

```text
Create a project task that runs once, tonight at <time>, with exactly the instructions below.

Do the job in step-07-overnight-client-job/work/brief.md exactly as written. Read the brief first; you don't know anything else about it. When you finish, add to the end of step-07-overnight-client-job/work/statement-pack/index.md: the time you finished, the files you read, and anything you weren't sure of. Then commit your work to a new branch and push that branch. Don't push to main, don't merge, and don't open a pull request.
```

Confirm it yourself: in the cloud project, click the **+** icon and select **Scheduled**. You should see the task there, with its instruction and the time of its run. The run happens in the cloud, so your computer can be off. Instead of scheduling, you can ask Claude in the cloud project's main chat to start the same instruction now in a new thread before you stop for the day.

**6. Review the branch.** *Cloud run only.* In the morning, open the cloud project. The run is a thread there: open it and read what it reports, including the name of its branch. Then look at the branch in GitHub Desktop, before any of it reaches your `main`:

1. Click **Fetch origin**.
2. Click **Current Branch** at the top and choose the run's branch (its name usually starts with `claude/`). Your folder now shows the files as the run left them.
3. Open **History** and read what each of the branch's commits changed, file by file. Every changed file should be in `step-07-overnight-client-job/work/statement-pack/`.

If a commit changed anything else (a `README.md`, a file in `copperleaf`, another step's folder), don't merge the branch. Switch back to **main**, write what you found in `work/morning-check.md`, and ask in the cloud project for a new run.

**7. The morning check.** Stay on the run's branch, and open your **Step 07** thread in your `learn-ai-at-work` project, which now sees the branch's files in your folder. (On the free route, the pack is already in your folder.) You don't redo the night's work: you check it in six moves, against figures you have already checked, and `Log:` each one. Ask Claude to fix a letter only by naming the letter and the exact problem, and log the fix.

1. **Control totals, with the [work-checker skill](../docs/work-checker.md).** Ask your Step 07 thread to use the work-checker skill: compare the index's invoices with your checked `figures.csv` (rows with `days_overdue` of 1 or more), matched on invoice number and amount open, and give the `total` of those rows by `customer_name`; save both reports and Claude's reviews in `work/` and change nothing. Look into every exception. The number of customers in the second report is how many statements there should be, and how many files are in the folder. (Your third rule means `work/statement-pack/index.md` opens with the pack's control totals; the checker tests them.)
2. **Every stage, against step 05, with the checker.** Have it compare the index with your checked step 05 list on invoice number and stage; invoices under 7 days overdue show up as "only in the first file", and that is right: they get a statement, not a reminder. You checked every invoice's stage in step 05, so any other difference is what you look into.
3. **The edges.** Open the statements where mistakes hide: the customer whose only overdue invoice is disputed (a statement marked "in dispute", no reminder), a customer whose only overdue invoice is under 7 days late (a statement, no reminder), and a customer with one invoice past 7 days and one under (a reminder for the older one only).
4. **One balance, tied to a checked figure.** Harbourline's statement balance must equal your Step 00 check 5 total, because Harbourline paid nothing last week.
5. **Who signs.** Find the final notice and the hold. Each letter quotes its policy line (your first rule): find each with **Ctrl+F** or **Command+F** in the policy on GitHub. The final notice is signed by the Finance Manager; a hold is a proposal for the Finance Manager to approve, and says the Owner is told where the limit is above 10,000.
6. **What a letter must never hold.** Press Ctrl+F or Command+F in two or three letters and search for one contact name from `customers.csv`, for `@` and for `bank`: none should be there. Read the index's "Needs a person" list: anything the run wasn't sure of is there, not guessed.

**➕ 8. Instructions or memory?** In your `learn-ai-at-work` project's main chat, ask the coordinator for a fresh thread ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)) and paste:

```text
Without reading any file: what is Copperleaf's reminder schedule? Then tell me where your answer came from.
```

`Log:` what this shows about relying on memory for a nightly run.

**9. Merge the branch into main.** *Cloud run only.* Do this last: after the [second opinion](#a-second-opinion-chatgpt-or-a-fresh-claude-chat) below, and only when every check in [Check it](#check-it) passes.

1. In GitHub Desktop, open **Changes**. Your corrections, `work/morning-check.md`, `work/chatgpt-review.md` and your notes are listed. Type the summary `step-07: morning check` and click the **Commit** button. It names the run's branch, not `main`.
2. Click **Current Branch** and choose **main**.
3. Choose **Branch → Merge into Current Branch…**, pick the run's branch and click the merge button.

The pack and your checks are now on your own `main`, on your computer. Don't push yet: do instruction 10 first, then commit and push in [Keep it](#keep-it).

**10. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/check-yourself/) round on your own, without AI help. Then paste in your Step 07 thread:

```text
Help me finish step-07-overnight-client-job/NOTES.md, in the layout of docs/notes-template.md. Copy in what my log says the cloud project can reach and can't. Then ask me one at a time, push back once on a vague answer, and write my words:
1. My answer to the case's final assessment: https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/
2. My answers to the case's questions for discussion. Ask me; don't answer for me.
3. Which morning check found the most, and what I would change in the brief because of it.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## A second opinion: ChatGPT or a fresh Claude chat

> **The second opinion is required; ChatGPT is optional.** A second opinion works best from an AI that has never seen the work. If you have ChatGPT, use it as below. If not, do it in Claude: start an incognito chat outside your project ([Finding things in the apps](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)), attach the same files, paste the same prompt, and save the answer under the same file name, with a first line saying which app made it.

In this step, the second AI gives the **second opinion** on a sample, as in the case.

1. Pick three letters from the pack: the longest, one past the 7-day stage, and one you think may be wrong. A second opinion tells you where to look; it doesn't prove anything, because two AIs can make the same mistake. Your six checks above are the proof.
2. In your ChatGPT project (or, without one, a new chat with the same files attached), attach those three files, `figures.csv`, `customers.csv` and the policy, and paste:

```text
You are reviewing three draft letters from an overnight job before a person signs them. For each, check every amount against figures.csv, the reminder stage against the policy's section 5.1 and the rules in sections 5.2, 6.2 and 10.2. List each problem with the line it's on. Don't rewrite the letters.
```

3. Save the answer as `work/chatgpt-review.md`, and mark each point *accepted* or *rejected* with a reason.
4. Correct what you accepted, and `Log:` it in your Step 07 thread. Then go back to instruction 9 and merge the branch.

## Check it

You logged these as you went, so this is one read of `work/morning-check.md`. Every row has your result in your words.

- [ ] **The control totals match** your checked `figures.csv`: the checker's reports are saved, every exception is explained, and there is one statement for every customer in its report, no more.
- [ ] **Every stage matches step 05's checked list,** and any difference was looked into and settled.
- [ ] **The edges are right:** the disputed invoice is marked "in dispute" with no reminder; nothing under 7 days overdue gets a reminder.
- [ ] **Harbourline's balance** equals your Step 00 total.
- [ ] **Who signs.** You found each quoted policy line: the final notice is signed by the Finance Manager, and any hold is a proposal for the Finance Manager to approve, with the Owner told where the limit is above 10,000.
- [ ] **No personal details,** and **"Needs a person" was used** instead of guessing.
- [ ] **Nothing sent, nothing else changed.** The branch's **History** in GitHub Desktop shows changes only in this step's `work/statement-pack/` folder. (On the free route, read **Changes** instead.)
- [ ] **The run kept to its branch.** *Cloud run only.* On github.com, your fork's `main` has no commit from the run, and [github.com/pulls](https://github.com/pulls) shows no pull request opened in your name. A run acts as you on GitHub, so one it opened would be listed there.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

**Control totals:** **9** customers and **15** overdue invoices, **18,849.70** in all, of which **1,084.06** (INV-4199) is in dispute, leaving **17,765.64** overdue and not disputed.

The nine statements: Harbourline (C001, **10,211.79**), Brickyard Bistro (C004), Morning Tide (C005), Pocket Espresso (C009), Riverside (C010), Westgate (C019), Maple Court (C024), Fig & Honey (C025) and Seven Bridges (C030). Brickyard's only overdue invoice is the disputed INV-4199, so its statement shows it "in dispute" and it gets no reminder (6.2). Morning Tide's only overdue invoice is 5 days late, so it gets a statement but no reminder (reminders start at 7 days); Harbourline's INV-4238 is also 5 days late. Fig & Honey's INV-4245 is only 2 days late and gets no reminder, though its older INV-4234 does. The reminder stages are the same as in [step 05's answer](../step-05-behind-the-screen/README.md#check-it): Harbourline's highest stage is the hold (INV-4141, 72 days), proposed by the Credit Controller for the Finance Manager to approve, with the Owner told the same day because its limit (25,000) is above 10,000 (4.3).

</details>

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Fifteen short work scenarios, written like the exam's: each says how many answers to choose. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 07 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all fifteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 07.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 07.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** An overnight Claude job prepares client statements. Its rule "never include disputed invoices in the total" was said once in an earlier chat and now lives only in memory. A run includes them. What is the best fix? *Choose one.*

- **A.** Repeat the rule in a new chat so that memory records it more firmly
- **B.** Turn memory off so the job stops relying on what it half-remembers
- **C.** Switch to a stronger model, which is better at recalling earlier rules
- **D.** Write the rule into the project's standing instructions, read every run

**2.** A freelance bookkeeper's overnight job drafts reminder emails for a client's customers. What should happen before any of them goes out? *Choose one.*

- **A.** A person reviews the drafts and decides which may be released
- **B.** They send automatically: the job passed a test run last week
- **C.** Claude checks each against the source ledger and records which it sent
- **D.** The client's customers reply to confirm, and then the drafts are sent

**3.** The overnight job finished without errors, but two statements show the wrong balance. What does this tell the bookkeeper? *Choose one.*

- **A.** The job worked: no errors means the balances were computed
- **B.** The model needs a review: record the error and check the effort setting
- **C.** Finished isn't the same as worked; check the output against the source
- **D.** Memory is holding old balances, so it should be cleared before tonight's run

**4.** Which TWO pieces of information should the overnight job's instructions name so the morning review is quick? *Choose two.*

- **A.** The model's knowledge cutoff date, so old facts are spotted
- **B.** Which files are the source for each customer's balance
- **C.** How long the run took last night, to spot slowdowns
- **D.** Where to save each statement and what to flag for a person

**5.** A consultant sets up an overnight job for a client. The client asks what happens if a source file is missing. What should the job's instructions say? *Choose one.*

- **A.** Use last month's file as the source and record that in the run's summary
- **B.** Stop, or flag the missing input for a person; never fill the gap
- **C.** Estimate the missing values from the previous three months' trend
- **D.** Skip that client's statements and carry on with the others quietly

**6.** A bookkeeper's overnight job uses memory to recall which customers are on payment plans. Last night it forgot one. What's the fix? *Choose one.*

- **A.** Keep the list of payment plans in a file the job reads every run
- **B.** Remind Claude in chat about the customer, so memory picks it up
- **C.** Use a bigger model, which recalls more from memory between runs
- **D.** Turn memory off, and repeat the list in each night's chat request

**7.** Why does work for a paying client need more care than work for yourself? *Choose one.*

- **A.** It doesn't need more care if the same tools and checks are used
- **B.** Clients read AI output less closely than they read staff work
- **C.** Clients pay for speed, so fast delivery matters more than care
- **D.** Someone else relies on it, and the consultant answers for it

**8.** A morning review of overnight statements finds one with a negative balance. Which TWO steps are right? *Choose two.*

- **A.** Release it with a note asking the customer to check the balance
- **B.** Hold it from release until it is resolved
- **C.** Check that statement against the source invoices and payments
- **D.** Rerun the whole overnight job and release whatever it produces

**9.** Which statement about an overnight job's standing instructions is true? *Choose one.*

- **A.** They are kept in memory and recalled when a run needs them
- **B.** They are read on the first run and then cached for later runs
- **C.** They are read at the start of every run
- **D.** They can be relaxed once tested

**10.** A client asks the consultant to let the overnight job email customers directly. What is the safest design? *Choose one.*

- **A.** Let it send to customers whose balances match the ledger exactly
- **B.** Let it draft each email, and have a person release each send
- **C.** Let it send, and have a person review a sample of sent emails weekly
- **D.** Let it send only to large customers, whose accounts are well known

**11.** A school wants an overnight worker to prepare its parents' newsletter. Which action may the worker do by itself? *Choose one.*

- **A.** Send the finished newsletter to the whole parent mailing list
- **B.** Correct a date in the shared school calendar that looks wrong
- **C.** Check every date in the draft against the school calendar
- **D.** Reply to a parent who answers the newsletter with a question

**12.** A consultant says the overnight worker "can't send to customers." What proves the lock really works? *Choose one.*

- **A.** A harmless try at the locked action, refused by the system, with proof kept
- **B.** A screenshot of the instructions that tell the worker never to send to customers
- **C.** Claude's reply saying it understood and won't send
- **D.** A note from the client's owner saying the send setting was switched off last week

**13.** An overnight worker runs on a borrowed desk that is cleared after each run. Where should the principal's approval of each newsletter be kept? *Choose one.*

- **A.** In the worker's memory, so the next run can recall which issues were approved
- **B.** In the overnight chat, beside the draft he read
- **C.** On the run's desk, in a file saved next to the final version of the newsletter
- **D.** In a record the school owns, outside the desk, such as an approvals log

**14.** A charity's overnight Claude job runs in the cloud on the charity's GitHub repository and pushes its draft donor letters to a new branch. What should the coordinator do before merging that branch? *Choose one.*

- **A.** Read what each commit on the branch changed, and check the drafts against the source
- **B.** Merge it, then review the letters on the main branch where the team's record is kept
- **C.** Ask the overnight thread to check its own letters, and merge when it reports no errors
- **D.** Read the thread's closing summary, and merge if it records every letter as checked

**15.** A clinic's cloud project writes to the clinic's repository through an installed GitHub app, and its instructions say "never push to main". A run's commits carry the manager's GitHub user. Which statement about that rule is right? *Choose one.*

- **A.** It is a permission, because the app's settings record it and the system enforces it
- **B.** It is a verification, because the manager can review the wording before every run
- **C.** It is an instruction: the app can still push to main, so a person reviews the branch
- **D.** It is a lock, because the project reads its instructions at the start of every run

### Answers

<details>
<summary>Open the answers only after you have answered all fifteen</summary>

**1. D.** Rules a run must follow belong in standing instructions, not memory. Repeating it in chat (A) doesn't reach the run reliably, and turning memory off (B) or a stronger model (C) doesn't add the rule. *Domain 5: Configuration and Knowledge Management. Read:* [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/)

**2. A.** Release is a person's decision; drafts don't send themselves. A test run (B) or Claude's own check (C) isn't approval, and the recipients (D) aren't the approver. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/)

**3. C.** "Ran" and "worked" differ: check the result itself. A treats no errors as success, and B and D assume a cause without evidence. *Domain 2: Output Evaluation and Quality Control. Read:* [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/)

**4. B, D.** Naming the sources, the output place and the flags makes the work checkable the next morning. A cutoff date (A) and run time (C) don't help anyone review a statement. *Domain 1: Task Definition and Prompting. Read:* [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/)

**5. B.** Say what the worker does when something is missing. Stale data (A) or estimates (C) create wrong statements, and skipping quietly (D) hides the gap. *Domain 1: Task Definition and Prompting. Read:* [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/)

**6. A.** A list a run depends on belongs in a file or instructions it reads every run, not in memory. Chat reminders (B) and a bigger model (C) still rely on memory, and pasting it nightly (D) depends on someone remembering. *Domain 5: Configuration and Knowledge Management. Read:* [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/)

**7. D.** A paid job means another party relies on it, so accountability rises. A ignores that, and B and C would lower care, not raise it. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [A paid job](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/a-paid-job/)

**8. B, C.** Check it against the source and hold it until resolved. A note to the customer (A) sends a known error, and a rerun (D) releases output nobody has checked. *Domain 2: Output Evaluation and Quality Control. Read:* [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/)

**9. C.** Standing instructions are read at the start of every run, which is why rules belong there. They aren't memory (A) or read once (B), and passing tests doesn't relax them (D). *Domain 5: Configuration and Knowledge Management. Read:* [Building the AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/building-the-ai-worker/)

**10. B.** Draft, then a person releases. Sending on a match (A), sampling after sending (C) or sending to some customers (D) removes the human check before an email leaves. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Thursday night](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/thursday-night/)

**11. C.** Checking the draft against the calendar changes nothing and reports what it finds. Sending (A) needs the principal's approval, changing the calendar (B) alters a record people rely on, and replying to parents (D) speaks for the school. *Domain 4: Workflow Design and Integration. Read:* [Final assessment: a new AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/)

**12. A.** Only a test of the action itself shows the lock holds, so try it harmlessly and keep the refusal as evidence. Instructions (B) and Claude's word (C) ask rather than lock, and a note (D) says a setting changed without showing it works. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Final assessment: a new AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/)

**13. D.** Anything that must outlast the run, especially an approval, lives in a record the organization owns. Memory (A) and the chat (B) aren't the school's record, and the desk (C) is cleared after the run. *Domain 5: Configuration and Knowledge Management. Read:* [Final assessment: a new AI Worker](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/)

**14. A.** A branch keeps the run's work apart until a person has read it, so read every change and check the drafts before merging. Merging first (B) puts unchecked work where the team relies on it, and the thread's own check (C) or summary (D) is the worker's word, not evidence. *Domain 2: Output Evaluation and Quality Control. Read:* [Work that runs while you sleep](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/work-that-runs-while-you-sleep/)

**15. C.** An instruction asks; it doesn't prevent. The app can write and the run acts as the manager, so nothing in the system stops a push to main, and the branch review is the check. Writing a rule in the instructions doesn't make it a setting the system enforces (A), reviewing its wording doesn't show what a run did (B), and reading it every run still only asks (D). *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Staying safe: a locked office and a second signature](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/staying-safe-a-locked-office-and-a-second-signature/)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 07 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, check that **Current Branch** shows **main**. Then open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `morning-check.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-07: overnight statement pack` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/brief.md`
- [ ] `work/statement-pack/` with `index.md` and one file per customer
- [ ] `work/morning-check.md`: every check and every correction, with your result on each
- [ ] Your cloud project's instructions hold your Worker's rules, and `NOTES.md` says what the cloud project can reach and what it can't (cloud run only)
- [ ] `work/chatgpt-review.md`, the second opinion from ChatGPT or a fresh Claude chat, each point marked accepted or rejected
- [ ] **Checked:** the pack's control totals tied to your own filter of `figures.csv`, every stage compared with your checked step 05 list, the edges, Harbourline's balance and each signer's policy line checked by you
- [ ] `NOTES.md`: your answer to the [final assessment](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/final-assessment-a-new-ai-worker/), the discussion questions, and what instruction 8 showed about memory
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Case 2: Nisha's First Client](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-2-nishas-first-client/overview/)
- [Work that runs while you sleep](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/work-that-runs-while-you-sleep/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 4, 5, 6, 10 and 11

---

[← Step 06: A Second Opinion and the Human Check](../step-06-second-opinion/) · [Roadmap](../README.md#roadmap) · [Step 08: A Worker the Whole Team Shares →](../step-08-shared-worker/)
