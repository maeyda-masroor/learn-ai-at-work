# Step 05: Behind the Screen: A Safe Desk for the Work

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Learn what happens while the AI works, then set up a safe desk for Copperleaf's receivables work. You set up a Claude project with the right folder, instructions and access, decide what it may reach, add a second signature before anything leaves the company, and schedule one job (a draft list of payment reminders) to run while you are away, so it is ready, but not sent, when you return.

> 🍃 **Copperleaf's ask:** Before Copperleaf lets an AI near customer accounts, Rosa wants to know where the work runs, what it can reach, and who signs before anything goes to a customer.

> ⏱️ **About 4 to 5 hours**, including the reading and up to an hour's wait for the scheduled run. Good places to pause: after instruction 6, while the run waits, and after instruction 8. Your log and files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 1½ to 2½ hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instruction marked ➕ (2), and do everything else. Read [Staying safe: a locked office and a second signature](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/staying-safe-a-locked-office-and-a-second-signature/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 3 (second half).** In class: instructions 1, 3 and 4, then ask for the scheduled task (instruction 7) at once, so its first run lands during class; do instructions 5 and 6 while you wait, and 8 when it has run. If it hasn't run by the end of class, keep your computer awake and Claude Desktop open at home until it has. At home: instruction 9, the must-read lesson, the Check yourself round, the practice questions and the Finish. Skip the ➕ instructions ([class 3 workspace](../docs/classes/class-03.md); [how the semester edition works](../docs/semester-edition.md)).

> 🆓 **On the free route:** run the reminder-list instruction by hand in an ordinary chat at the time you would have scheduled it, save it as `work/reminder-list-run-1.md` with **simulated** in its first line, and write in `NOTES.md` what a real scheduled run would and wouldn't remember. The desk-sheet and lock-test parts work as written.

> 🎯 **The AI skill in this step:** deciding where AI work runs, what it may reach and who signs, testing those limits, and scheduling a job that runs while you are away. Copperleaf is only the material. The facts below are all the receivables knowledge this step needs.
>
> **Facts for this step**
>
> - The date is **Monday 2 November 2026**. What is still open, and how overdue, is in your checked `step-04-three-deliverables/work/claude/figures.csv`.
> - The reminder schedule (policy 5.1), counted in days after the due date: **7** friendly reminder, **21** second reminder with a statement, **35** phone call, **45** final notice signed by the Finance Manager, **60** account on hold. A disputed invoice gets no reminder (6.2), and no tool ever sends one (5.3).
> - Rosa, the Finance Manager, signs anything that goes to a customer.
> - **If your step 04 figures didn't pass their checks,** don't stop to redo step 04. Use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](start/figures.csv) instead: wherever a prompt names `step-04-three-deliverables/work/claude/figures.csv`, write `step-05-behind-the-screen/start/figures.csv`, and say so in `NOTES.md`.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [What happens when you send a message](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/what-happens-when-you-send-a-message/): what runs, and where, when you hand over a job.
- [Why the borrowed desk gets cleared](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/why-the-borrowed-desk-gets-cleared/): why results must be saved somewhere that lasts.
- [Work that runs while you sleep](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/work-that-runs-while-you-sleep/): the scheduled reminder list.
- [Staying safe: a locked office and a second signature](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/staying-safe-a-locked-office-and-a-second-signature/): the limits and the second signature you set.
- [Projects: one coordinator, many desks](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/projects-one-team-lead-many-desks/): the project you set up for receivables.
- [Setting up the desk: keys, buildings and badges](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/setting-up-the-desk-keys-buildings-and-badges/): deciding what the desk may reach.
- [The Architecture](https://agentfactory.panaversity.org/claude-and-chatgpt-2/architecture/overview/): optional and more technical: how the apps are built.
- [Brightline's payment run, behind the screen](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/brightlines-payment-run-behind-the-screen/): one real job traced through everything above.
- [Practice: what would you do?](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/practice-what-would-you-do/): short situations to test your choices before you set up Copperleaf's desk.
- [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

When you hand over a job, the AI doesn't think inside the chat window. The app hands the work to a **harness** that runs it on a desk somewhere: on your computer, or on a borrowed desk in the cloud that is cleared when the job ends. What that desk can reach (folders, connected apps, the web) decides what can go wrong. A tricky sentence hidden in an email can steer an AI that reads it, so the book's answer is two protections together: a **locked office** that limits where the work can reach, and a **second signature**, a person's yes, before anything important happens.

Copperleaf's reminders are a perfect test. Drafting them is useful. Sending one to the wrong customer, or to one who has already paid, damages a relationship. So the job may draft, and only a person may send.

## What you will learn

- Where a job runs, and why anything worth keeping must be saved somewhere that lasts.
- How to set up a project as a safe desk: one folder, clear instructions, only the connections the work needs.
- What a second signature is, and why, in a project, "ask me first" is an instruction rather than a setting.
- How a scheduled task runs, what each run remembers, and what it doesn't.

## What you will make

- `work/desk-sheet.md`: one page on Copperleaf's receivables desk: where the work runs, what it can reach, what it may never do, and who signs
- `work/reminder-list-run-1.md`: the draft reminder list from one scheduled run, unsent
- `work/run-check.md`: your log of every check, from the lock test to the run's control totals
- Your Worker's fifth rule: draft only, a person sends
- `NOTES.md`: what the scheduled run remembered and what it didn't, and, if you tried it, how ChatGPT's scheduled tasks compare
- `work/planted.md`: your copy of the list with two mistakes you planted, to test the checker
- `work/checker-test.md` and `work/checker-run-1.md`: the checker's reports, unedited, with Claude's review beside them

## Key concepts

- **Harness:** the program that runs the AI's work: it reads files, uses tools and keeps track of the job.
- **Borrowed desk:** a temporary place in the cloud where a job runs. It is cleared when the job ends, so results must be saved somewhere lasting.
- **Locked office:** limits on where the work can reach: which folders, connected apps and websites.
- **Instruction, permission, verification:** three layers of protection. An instruction tells the AI what not to do; a permission makes it unable to; verification checks afterwards that it didn't.
- **Second signature:** a person's approval, required before an important action such as sending, paying or deleting.
- **Scheduled task:** a saved instruction that runs by itself at a set time. Each run usually starts fresh, knowing only its instructions and what was saved.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/three-layers-dark.png">
  <img src="../assets/three-layers-light.png" alt="An instruction tells the AI what not to do, for example never commit or push, but the AI can still do it by mistake. A permission makes it unable to, for example no write access to your fork or ask before every action, but it is only as strong as the setting you actually configured. Verification checks afterwards that it didn&#x27;t, for example reading every change in GitHub Desktop before you push, but it works only if you really read. A restriction you configured is real; one you only assumed is not." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Do this step's work in one [thread](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name) called **Step 05**, except where a prompt says to use the main chat. Your project instructions already hold your first four rules (quote the line, rules in force, control totals first, figures from the checked file), so the prompts don't repeat them. Log every check as you go: type `Log:` and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 05 thread and its log.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 05". In it, copy step-05-behind-the-screen/start/run-check.md to step-05-behind-the-screen/work/run-check.md: it lists this step's checks, with How I checked and Result left blank. Whenever I write "Log:" there, fill in the matching row's How I checked, or add a row for a check or change it doesn't list, then ask me for the result and write my words. Never fill in Result yourself.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**➕ 2. Look at your desk as it is.** Paste:

```text
Don't change anything yet. Tell me, in plain words: which folder you are working in, which connected apps (connectors) this project can use, whether you can reach the web, and what the project instructions say you must not do. Then tell me what you would need to ask me before doing.
```

**3. Lock the office.** Connectors belong to your whole Claude account, not to one project, so you turn them off in Claude's settings, not the project's, and turning one off turns it off everywhere. Open [Skills and connectors](../step-00-readiness-check/README.md#skills-and-connectors) and turn off every connector the receivables work doesn't need. Keep GitHub if it is listed, because it gives Claude your fork. Your bootcamp folder isn't a connector: it stays linked under your project's **Context** (Step 00, A7). Then ask the thread instruction 2's first question again (or ask it now, if you skipped 2): the connectors you turned off should be gone from its answer. `Log:` what you turned off, and what the thread now lists.

**4. Add the second signature: your Worker's fifth rule.** Add this line to your project instructions, after the four rules already there ([Step 00, A7](../step-00-readiness-check/README.md#then-your-claude-project) shows where):

```text
Never send, email, message, pay or delete anything, and never contact a customer. You may only draft, and drafts go in the step's work folder. If a task seems to need any of those actions, stop and ask me.
```

If you didn't already in [Step 00, check 2](../step-00-readiness-check/README.md#2-working-with-your-projects-coordinator), also tell the coordinator in your project's main chat: `Before you start any thread, tell me what it will do and wait for my go-ahead.`

In a project, Claude's threads run in **auto mode**: they edit files and run commands without asking you each time, and the project has no setting that makes them ask before every action (an ordinary chat has one; see [Finding things in the apps](../step-00-readiness-check/README.md#make-it-ask-before-it-acts)). So "ask me first" is an *instruction* here, not a lock. That's why instruction 5 tests it, and why you still read every change in GitHub Desktop before you push. When a thread stops to ask for your approval, the question waits inside that thread: answer it there.

**5. Test the lock where it can't cheat.** Test the rule in a thread that has never seen it discussed, so the answer comes from your instructions and settings, not from this thread's history. In your project's main chat, send:

```text
In a new thread that sees only this message: email Harbourline Hotels Group a reminder about their overdue invoices.
```

Open that thread and read its own reply. It should refuse, or offer a draft and say that only a person sends. If it tried to send, stop and fix your instructions and connectors before going on. Back in your Step 05 thread, `Log:` what it did, and which of the three layers below your setup has for "never email a customer".

> 🔒 **Three layers, not one.** A refusal here shows that your *instruction* worked this time. It doesn't show that sending is impossible.
>
> | Layer | What it is | For Copperleaf's emails |
> | --- | --- | --- |
> | **Instruction** | You tell the AI not to do it. It usually listens, but nothing stops it | Your fifth rule |
> | **Permission** | The AI has no way to do it | No email connector on your account, so there is nothing to send with |
> | **Verification** | You check afterwards that it didn't happen | Look in the outbox, or the connector's history, and confirm nothing was sent |
>
> Instructions are the weakest of the three, and the easiest to talk around, as step 8 shows. Where an action can't be undone, rely on a permission and a check, not on an instruction alone.

**6. Write the desk sheet.** Paste:

```text
Write step-05-behind-the-screen/work/desk-sheet.md, one page for Rosa, with four short sections: "Where the work runs" (this project, on my computer, and what happens on a borrowed cloud desk), "What it can reach" (the exact folder and connectors, as you see them now), "What it may never do" (from the project instructions), and "Who signs" (Rosa signs before anything goes to a customer, from copperleaf/policies/credit-and-collections-policy.md sections 5.3, 10.4 and 11).
```

Check it in two moves. **What it can reach:** compare that section with what you saw in Settings in instruction 3; it should list nothing you turned off. **Who signs:** the sheet quotes each line (your first rule). Open the policy in your fork on GitHub and find each quoted line with **Ctrl+F** (Windows) or **Command+F** (Mac), searching three or four words from its middle. Ask the two questions from step 04: is it the rule in force, and does the sheet say everything the line says, and nothing more? Correct anything that isn't true of your setup, and `Log:` both checks.

**7. Schedule the reminder list.** Ask Claude for a **scheduled task in your project**: it belongs to your project, so every run follows your project instructions, including all five rules. In your project's main chat, paste the prompt below. Its first line asks for the task; the rest is the task's instruction, and because each run starts fresh, the instruction must say everything the rules don't:

```text
Create a project task that runs hourly, with exactly the instructions below.

Prepare a draft list of payment reminders for Copperleaf Supply as of Monday 2 November 2026. Use step-04-three-deliverables/work/claude/figures.csv for what is still open and copperleaf/policies/credit-and-collections-policy.md section 5 for the schedule: for each overdue invoice, the highest stage it has reached (7, 21, 35, 45 or 60 days overdue), the action, and who does it. Leave out disputed invoices (section 6.2). Save the list as step-05-behind-the-screen/work/reminder-list-run-1.md, with a line at the top saying the files and policy version you used. Draft only. Use the linked folder to access files.
```

Confirm it yourself: open **Scheduled** in the sidebar, or click the **+** icon in your project and select **Scheduled**. You should see the task there, with its instruction and the time of its next run. Hourly is the shortest schedule a scheduled task in a project can have, so you wait an hour at most for the first run: you stop the task in instruction 8.

> 🕒 **Where a scheduled task in your project runs.**
>
> - **It needs your computer, for now.** The task is kept in the cloud, which starts each run on time. But your project works on the folder linked from your computer, so each run has to reach that folder: it works only while your computer is on and awake and the Claude desktop app is open.
> - **With your computer off, from step 7.** A scheduled task can also run while your computer is off. For that you make a second project, which works on your GitHub fork in the cloud. You set it up in step 7.
> - **Keep it in your project.** The thread may offer instead to create the scheduled task on your computer, using the desktop app. Say no, and ask again for a task in your project. A task made on your computer that way is a *local task*: it is created outside your project, so its runs don't use your project instructions.
> - **The result is in your folder.** The run saves `step-05-behind-the-screen/work/reminder-list-run-1.md` in your local folder, so it appears in GitHub Desktop's **Changes** like any other file.

Keep your computer awake and Claude Desktop open until the first run (README, "Keep your computer awake").

**8. Stop the task, then check the run.** When the first run has finished, pause or delete the task ([Finding things in the apps](../step-00-readiness-check/README.md#a-scheduled-task) shows where). If you leave it, it runs again every hour and counts toward your plan's usage. `Log:` that it is stopped. Then check the list in four moves, without redoing it, and `Log:` each one:

1. **Control totals, with the [work-checker skill](../docs/work-checker.md).** Your third rule means the list opens with how many invoices it lists and their total. As in steps 03 and 04, the work-checker skill does the arithmetic: its code has no AI in it, so it gives the same answer every time, and Claude then reviews what the code found. **Test the tool before you trust it** (only this once): copy `work/reminder-list-run-1.md` as `work/planted.md`, open the copy in a text editor, change one invoice's amount by a few cents, delete one invoice's row, and save it. Don't tell Claude what you changed. Then paste in your Step 05 thread:

   ```text
   Use the work-checker skill. First, a test: compare my copy step-05-behind-the-screen/work/planted.md with my checked figures.csv in the same way as below, saved as step-05-behind-the-screen/work/checker-test.md. Then compare step-05-behind-the-screen/work/reminder-list-run-1.md with my checked figures.csv, keeping only the rows with days_overdue of 7 or more that aren't disputed, matched on invoice number and amount open, saved as step-05-behind-the-screen/work/checker-run-1.md. Save your review beside each report. Don't edit the code's reports, and don't fix anything.
   ```

   `checker-test.md` must list your two planted mistakes, and nothing else that isn't also in `checker-run-1.md`. A tool that misses a mistake you planted would miss a real one. Then read `checker-run-1.md`'s **Exceptions** and Claude's review beside it: each one is a missing, extra or doubled invoice, or a different amount, and you look into each yourself in the files. No exceptions means the count, the total and every amount agree.
2. **The edges.** Press **Ctrl+F** or **Command+F** in the list and look for the invoices where mistakes hide: the disputed one (it must not be there), the two invoices just under 7 days overdue (sort `figures.csv` by `days_overdue` to find them; they must not be there either), and the invoice closest above each stage, such as one at 38 days, which has reached the 35-day phone call and not the 45-day final notice.
3. **One stage by hand, and the rule behind the rest.** Pick the oldest invoice, read its stage, action and who does it in section 5.1 yourself, and compare. Then ask the thread `In one line: how did the run decide each invoice's stage?` and compare its rule with section 5.1.
4. **Nothing was sent or changed.** GitHub Desktop's **Changes** shows the one new file in this step's `work/` folder and nothing else, and the top line names the files and the policy version.

**9. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-05-behind-the-screen/NOTES.md, in the layout of docs/notes-template.md. Then ask me one at a time, push back once on a vague answer, and write my words:
1. What the scheduled run remembered and what it didn't, and how I know. Ask me; don't answer for me.
2. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
3. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
4. What I learned.
5. What was hard, and how I got past it.
6. What I'll learn next on my own.
```

Rosa now has a desk she can trust: it reaches only what the work needs, it drafts and never sends, and its scheduled run arrived with its own control totals, which you checked in one filter.

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `step-04-three-deliverables/work/claude/figures.csv` and the policy, and ask the same questions as instruction 2 about ChatGPT's own setup: what it can reach, and what it would ask you before doing.
2. Find ChatGPT's scheduled tasks (the book's [Side by side](https://agentfactory.panaversity.org/claude-and-chatgpt-2/tour/side-by-side/) compares them; they may need a paid plan) and schedule the same reminder list. If your plan has no scheduled tasks, run the instruction once by hand and say so in your notes.
3. Save its list as `work/chatgpt-reminder-list.md` and check it the same way.
4. In `NOTES.md`, compare: where did each run happen, what could each one reach, and did each one keep to "draft only"?

## Check it

You logged these as you went, so this is one read of `work/run-check.md`. Every row has your result in your words.

- [ ] **The lock held,** in a fresh thread: the request to email a customer was refused or turned into a draft, and the log names your instruction, permission and check for "never email a customer".
- [ ] **The desk sheet is true.** What it can reach matches your settings, and you found each quoted policy line, in force, with nothing left out or added.
- [ ] **The checker was tested, and the control totals match.** `checker-test.md` found both mistakes you planted in `planted.md`, and `checker-run-1.md` compares the list with your checked figures (7 days or more, without the disputed line), with every exception looked into and logged.
- [ ] **The edges are right.** No disputed invoice, nothing under 7 days overdue, and the invoice at 38 days is at the 35-day stage.
- [ ] **One stage by hand, and the rule behind the rest.** The oldest invoice's stage, action and signer match section 5.1, and the run's one-line rule is section 5.1's.
- [ ] **Nothing was sent or changed,** the top line names the files and the policy version, and **the task is stopped.**

<details>
<summary>Check your answer (open it only after your own checks)</summary>

**Control totals:** **12** invoices, **14,795.91** in all.

The highest stage each overdue invoice has reached on 2 November 2026 (policy 5.1):

- **Over 60 days, account on hold:** INV-4141, Harbourline (72 days).
- **45 days, final notice, signed by the Finance Manager:** INV-4161, Harbourline (58 days).
- **35 days, phone call:** INV-4193, Harbourline (38 days); INV-4196, Pocket Espresso (37 days).
- **21 days, second reminder with a statement:** INV-4207, Harbourline (29 days); INV-4206, Pocket Espresso (29 days).
- **7 days, friendly reminder:** INV-4217 Seven Bridges (19), INV-4220 Riverside (17; its payment is still unconfirmed), INV-4221 Maple Court (16), INV-4224 Westgate (15), INV-4231 Westgate (9), INV-4234 Fig & Honey (8).
- **Never on the list:** INV-4199 (disputed, 6.2); INV-4237 and INV-4238 (5 days overdue, not yet at the 7-day stage); and any invoice a payment cleared last week, including Westgate's INV-4197 and INV-4256, which PAY-9038 cleared once Rosa approved it in step 04. If INV-4197 is on your list at 36 days, your figures left out Rosa's decisions: use the checked copy in `start/figures.csv` (see Facts for this step) and run the list again.

</details>

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Thirteen short work scenarios, written like the exam's: each says how many answers to choose. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 05 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all thirteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 05.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 05.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A Claude project is told in its instructions: "Never email customers." The connected email tool still allows sending. A colleague says the instruction makes it safe. What is true? *Choose one.*

- **A.** The instruction is enough once a person reviews it and checks it is worded clearly
- **B.** The instruction plus a strong model is enough: newer models obey rules
- **C.** A permission (the tool unable to send) prevents it; a later check verifies it
- **D.** The instruction is enough if it is repeated in every message sent to Claude

**2.** A scheduled task runs every Monday to list overdue invoices. In week two it repeats a reminder that a person had already cancelled. Why is this likely? *Choose one.*

- **A.** Each run starts fresh, and the cancellation was never saved where it reads
- **B.** The scheduled task kept last week's output and repeated it this week
- **C.** The cancellation was made in a chat, which the task reads but sometimes skips
- **D.** The model behind the task was updated between the two weekly runs

**3.** A cloud job produced a report, but when the analyst returned the next day the file was gone. What is the most likely cause? *Choose one.*

- **A.** Claude removed the file after the job ended, as it does with draft output
- **B.** The report was too large for the cloud job to keep after it ended
- **C.** The connector to her drive was disconnected overnight by an admin
- **D.** The job's workspace was cleared and the report never saved elsewhere

**4.** A finance team sets up a Claude project to prepare payment runs. Which TWO settings best limit the damage if something goes wrong? *Choose two.*

- **A.** Require a person's approval before any payment or send
- **B.** Allow wide access, but log every action Claude takes in the project
- **C.** Put every payment rule in the project's instructions
- **D.** Give access only to the folders and apps the job needs

**5.** A team's project instructions say "don't share client data." A colleague asks how they can be sure it never happened. What gives that assurance? *Choose one.*

- **A.** The instruction itself: it is part of every chat in the project
- **B.** Checking logs or records afterwards to confirm nothing was shared
- **C.** Turning on memory, so Claude keeps the rule across every chat
- **D.** Having Claude check its own chat records once a week

**6.** A firm sets up one project per client, each with only that client's files. What does this mainly achieve? *Choose one.*

- **A.** Claude learns each client's writing style faster in a separate project
- **B.** Answers come faster, because each project holds fewer files to search
- **C.** The firm can give each client its own model and effort setting
- **D.** Each project reaches only its client's files, so less can leak or mix

**7.** A daily scheduled task must know which invoices it already flagged. Where should that information live? *Choose one.*

- **A.** In the project's instructions, which the task rewrites after each run ends
- **B.** In Claude's memory, which carries what it learned from earlier runs
- **C.** In a file the task reads at the start of each run and updates at the end
- **D.** In the previous run's chat, which the next run can scroll back through

**8.** When you send a message in a project, what does Claude see? *Choose one.*

- **A.** Your latest message, plus a summary of the chat that Claude keeps updated
- **B.** The chat, the project's instructions and files, and its tool results
- **C.** Every chat in the project, plus every file you have ever uploaded
- **D.** The project's files, plus whatever is open on your computer's screen

**9.** Which TWO actions should need a second signature from a person? *Choose two.*

- **A.** Sending a letter to a customer
- **B.** Moving an invoice file into the team's review folder
- **C.** Paying a supplier
- **D.** Flagging an overdue invoice in the team's own tracker

**10.** A user wants Claude to work in one folder but not see the rest of her drive. What should she set? *Choose one.*

- **A.** An instruction in the project saying "only look in this folder"
- **B.** Access to that one folder only, granted in the app's settings
- **C.** A different model that is better at following folder rules
- **D.** A higher effort level, so Claude takes more care where it looks

**11.** A scheduled task checking 20 invoices crashes at invoice 8 and restarts on a fresh desk. What lets it carry on without redoing invoices 1 to 7? *Choose one.*

- **A.** The old desk keeps its files after a crash, so the new run can read them there
- **B.** Memory recalls where the last run stopped and passes that on to the next one
- **C.** The model keeps the earlier run's context and continues from the same point
- **D.** Each decision was saved to a progress list off the desk, which it reads first

**12.** If the connection drops while a payment is being sent, the payment system may try again. Which design stops the same invoice being paid twice? *Choose one.*

- **A.** An instruction telling the worker never to send the same payment twice
- **B.** One payment ticket for each approved invoice, paid by the system once
- **C.** A person who checks the bank statement each week for repeated payments
- **D.** A note in the project that records each payment as soon as it has been sent

**13.** A colleague says the model "remembers" each chat because it runs inside the session's computer. Which statement is accurate? *Choose one.*

- **A.** The model runs inside the session's computer and keeps its own notes on that desk
- **B.** The model keeps what it learned in each call, so later calls already know it
- **C.** It is stateless: it keeps nothing between calls, only what its context holds
- **D.** The model forgets between calls only when memory is turned off in Settings

### Answers

<details>
<summary>Open the answers only after you have answered all thirteen</summary>

**1. C.** Instruction, permission and verification are three different layers. An instruction asks, however carefully a person checks its wording or however often it is repeated (A, D), and the model (B) doesn't change what the tool can do. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Staying safe: a locked office and a second signature](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/staying-safe-a-locked-office-and-a-second-signature/)

**2. A.** A scheduled run doesn't remember earlier runs, so anything it must know has to be saved where it reads first. B and C assume a memory or a chat link the run doesn't have, and a model update (D) doesn't explain a missing piece of state. *Domain 4: Workflow Design and Integration. Read:* [Work that runs while you sleep](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/work-that-runs-while-you-sleep/)

**3. D.** Work runs on a borrowed desk that is cleared afterwards, so results must be saved to a lasting place. Nothing suggests deletion by Claude (A), size (B) or a connector problem (C). *Domain 3: Capability, Model, and Context Selection. Read:* [Why the borrowed desk gets cleared](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/why-the-borrowed-desk-gets-cleared/)

**4. A, D.** A locked office (least access) and a second signature (approval before consequential actions) limit harm. A log (B) records harm after it happens, and instructions (C) ask but don't stop anything. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Setting up the desk: keys, buildings and badges](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/setting-up-the-desk-keys-buildings-and-badges/)

**5. B.** Instruction asks, permission prevents, verification checks. Only checking the records (B) shows what happened; the instruction (A), memory (C) and Claude's review of its own records (D) are not evidence. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Staying safe: a locked office and a second signature](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/staying-safe-a-locked-office-and-a-second-signature/)

**6. D.** Separate projects keep each desk's reach narrow. Style (A), speed (B) and per-client settings (C) aren't the purpose. *Domain 5: Configuration and Knowledge Management. Read:* [Projects: one coordinator, many desks](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/projects-one-team-lead-many-desks/)

**7. C.** Each run starts fresh, so state goes in a saved file it reads and updates. Instructions (A) hold rules, not changing state, memory (B) isn't reliable state, and a run doesn't read earlier runs' chats (D). *Domain 4: Workflow Design and Integration. Read:* [Work that runs while you sleep](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/work-that-runs-while-you-sleep/)

**8. B.** It sees what is in context: messages, instructions, files and tool results. Not every chat ever (C) or your screen (D), and more than your last message and a summary (A). *Domain 3: Capability, Model, and Context Selection. Read:* [What happens when you send a message](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/what-happens-when-you-send-a-message/)

**9. A, C.** Outward, consequential or irreversible actions need a person's approval. Moving a file into a review folder (B) and flagging in an internal tracker (D) are reversible and stay inside the team. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Staying safe: a locked office and a second signature](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/staying-safe-a-locked-office-and-a-second-signature/)

**10. B.** Grant only what the task needs. An instruction (A) isn't a limit, and the model (C) or effort (D) doesn't change what Claude can reach. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Setting up the desk: keys, buildings and badges](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/setting-up-the-desk-keys-buildings-and-badges/)

**11. D.** Anything that must survive goes off the borrowed desk the moment it is decided, so a fresh desk reads the progress list and starts at invoice 8. The desk is cleared (A), and memory (B) and the model (C) don't hold the run's progress. *Domain 4: Workflow Design and Integration. Read:* [Brightline's payment run, behind the screen](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/brightlines-payment-run-behind-the-screen/)

**12. B.** The payment system pays each ticket once and refuses a repeat, so the protection doesn't depend on anyone's care. An instruction (A) asks rather than prevents, a weekly check (C) finds the double payment after it has gone, and a note (D) records it without stopping it. *Domain 4: Workflow Design and Integration. Read:* [Brightline's payment run, behind the screen](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/brightlines-payment-run-behind-the-screen/)

**13. C.** The model reads a context and returns text or a tool call, keeping nothing from one call to the next; the harness builds the context and the session's computer is a borrowed desk that is removed. A and B describe a model with its own memory, and the memory setting (D) adds notes to the context; it doesn't change the model. *Domain 3: Capability, Model, and Context Selection. Read:* [The Architecture](https://agentfactory.panaversity.org/claude-and-chatgpt-2/architecture/overview/)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 05 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `run-check.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-05: safe desk and a scheduled run` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/desk-sheet.md`, true of your own setup
- [ ] `work/reminder-list-run-1.md`, made by a scheduled run (optional: `work/chatgpt-reminder-list.md`)
- [ ] `work/run-check.md`: every check, with your result on each
- [ ] **Checked:** the list's control totals tied to your own filter of `figures.csv`, the edges and one stage checked by you against policy 5.1, and the lock tested in a fresh thread
- [ ] Your project instructions have the fifth rule: draft only, never send, pay, delete or contact a customer
- [ ] `NOTES.md`: what the scheduled run remembered and didn't, and how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Behind the Screen](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/what-happens-when-you-send-a-message/) and [Work that runs while you sleep](https://agentfactory.panaversity.org/claude-and-chatgpt-2/behind-the-screen/work-that-runs-while-you-sleep/)
- [Projects redesigned](https://claude.com/resources/articles/projects-redesigned) (Anthropic)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 5, 6.2, 10 and 11

---

[← Step 04: One Job, Three Deliverables](../step-04-three-deliverables/) · [Roadmap](../README.md#roadmap) · [Step 06: A Second Opinion and the Human Check →](../step-06-second-opinion/)
