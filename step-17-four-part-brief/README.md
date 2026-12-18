# Step 17: The Four-Part Brief

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Brief the Receivables Worker the way Part II teaches: by its outcome, context, format and constraints, naming only the steps that must be followed. You write the brief for the weekly receivables run, name the governed source in its context, break the job into stages with a check between them, fix a weak result by changing only the part of the brief that failed, and run it again in a fresh chat to prove the brief stands on its own.

> 🍃 **Copperleaf's ask:** Ben, Copperleaf's credit controller, will run the weekly job when you are on leave. Rosa wants a brief that gives Ben the same result you get.

> ⏱️ **About 4½ to 6 hours**, including the reading. Good places to pause: after instruction 3, after instruction 5, after instruction 8, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 2½ to 3½ hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instruction marked ➕ (8), and do everything else. Read [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 9.** In class: instructions 1 to 7 and 9. At home: instruction 10, the must-read lesson, the Check yourself round and the practice questions. Skip the ➕ instructions ([class 9 workspace](../docs/classes/class-09.md); [how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: Modify.** The prompts are given, but they are a starting point. Before you paste each one, read it and change what doesn't fit what you found in earlier steps (a file name, a check, a limit). In `NOTES.md`, record one prompt you changed, and why.

> 🎯 **The AI skill in this step:** writing a Four-Part Brief (outcome, context, format and constraints), breaking a job into stages with a check between them, and fixing a weak result by changing only the part of the brief that failed. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`. Your checked figures are in `step-04-three-deliverables/work/claude/figures.csv`. If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [Part II: Managing AI Workers](https://agentfactory.panaversity.org/managing-ai-workers/overview/): what this part of the book covers, and its capstone.
- [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/): the four parts of the brief.
- [5.2 Iterate: change the part that failed](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/): fixing a weak result.
- [5.3 Decompose complex requests](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/decompose/): stages, with a check between them.
- [5.4 Run the brief in your own app](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/both-ai-vendors/): running it in both apps.
- [Lab 5: the payment-run brief](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/lab/): the book's version, on accounts payable. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

Part II is about managing a worker, and managing starts with the brief. The book's **Four-Part Brief** has an **outcome** (what exists when the work is done, ending with a "done when" test), a **context** (who it is for, and which source wins when sources disagree), a **format** (the shape the next reader needs) and **constraints** (the content rules, and how far the worker may go alone). It names a step only when the step is a **control**: required by policy, law or a system that uses the result. Everything else is method, and method is the worker's job.

A good brief is also a test. When a result is weak, you can read it against the four parts and find the one that caused the problem, then change only that part. That is how Ben gets your result: not by copying your chat, but by running a brief that leaves nothing to guess.

## What you will learn

- The four parts of a brief, and what each one fixes.
- Which steps belong in a brief (controls) and which don't (method).
- How to name the governed source, so the worker knows which file wins.
- How to read a weak result as a test of the brief, and change only the part that failed.
- How to split a big job into stages, with a stop for a person's decision.

## What you will make

- `work/brief.md`: the Four-Part Brief for the weekly receivables run, with each iteration recorded
- `work/runs/`: the staged run in Claude and a fresh-chat run of the same brief (optionally, ChatGPT's run too)
- `work/iterations.md`: each weak result, the part of the brief that caused it, and the change
- `work/role-contract.md`: version 4, pointing to the brief
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: how the two apps compared (if you did the optional ChatGPT part), and what Ben would need besides the brief
- the checker's report for each stage, in `work/runs/claude/`, unedited, with Claude's review beside it

## Key concepts

- **Outcome:** what exists when the work is done, so someone else can tell it's finished, ending with a "done when" sentence.
- **Context:** who the work is for, and which source is the authority when sources disagree.
- **Format:** the shape the result's next reader needs: a table, a file, a memo.
- **Constraints:** the content rules (what the result must keep, leave out or avoid) and the autonomy (how far the worker may go alone).
- **Control:** a step the brief must name because policy, law or a system requires it. Other steps are method, left to the worker.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/four-part-brief-dark.png">
  <img src="../assets/four-part-brief-light.png" alt="A one-line request leaves the AI to guess. A Four-Part Brief has an outcome (what exists when the work is done, ending with a done-when sentence), context (who it is for, and which source wins when sources disagree), format (the shape the next reader needs) and constraints (content rules and how far the worker may go alone). It also names any control step that policy, law or a system requires; every other step is method, left to the worker." width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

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

**5. Run it.** In your project's main chat, ask the coordinator for a fresh thread ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)) and paste:

```text
Run step-17-four-part-brief/work/brief.md, stage 1 only, as of Monday 2 November 2026. Save the results in step-17-four-part-brief/work/runs/claude/. Then stop.
```

You have checked every one of these results before, so you don't work anything out again. For each stage, ask the thread to use the [work-checker skill](../docs/work-checker.md) to run `compare` on the stage's result and your checked result named below, and save its report in `work/runs/claude/`. Look into each exception, and `Log:` each comparison:

- **Stage 1:** its control totals (payments in, matched, needing a person) with step 03's checked matches. Then the edge: the payments that need a person, line by line against step 03's. If one differs, is it a payment your step 09 corrections settled? That is the brief working, not an error.
- When stage 1 is right, reply `Go on to stages 2 and 3.` in that thread.
- **Stage 2:** its total open and overdue with your step 04 figures, or step 09's corrected figures if your corrections file settled a payment.
- **Stage 3:** its count and total with the reminder list you checked in step 05.

**6. Change the part that failed.** Look at every weak spot in the run: a missing column, a vague reason, a reminder without a section, a file it shouldn't have read, a result that didn't open with its control totals. For each, tell Claude in your Step 17 thread: what was weak, which of the four parts caused it (or whether it was the worker, not the brief), and the one change. Ask it to write your words in `iterations.md`, make only that change to `brief.md`, and run that stage again in a fresh thread. Stop when a run passes, or after three iterations.

**7. Find out why a prompt went generic.** In an ordinary chat (outside your project, see [Finding things in the apps](../step-00-readiness-check/README.md#an-ordinary-chat-outside-the-project)), ask: `Write a reminder to a customer about an overdue invoice.` You will get something generic. Back in your Step 17 thread, say which parts of a brief were missing, and ask Claude to add your words to `iterations.md`. Then rewrite the request with the four parts, try it in the same ordinary chat, and `Log:` what changed.

**➕ 8. The proof: a fresh chat.** In the main chat, ask for a brand-new thread that sees only this message ([how](../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)), attach nothing extra, and paste only:

```text
Run step-17-four-part-brief/work/brief.md, all stages, as of Monday 2 November 2026, stopping where it says. Save results in step-17-four-part-brief/work/runs/fresh/.
```

Compare its control totals with the figures you checked, not with instruction 5's run: two runs agreeing is not proof. That is what Ben would get. `Log:` it.

**9. Draft 4 of the contract.** Paste:

```text
In step-17-four-part-brief/work/role-contract.md, add the weekly run's brief (work/brief.md) under Procedures, and a Change log line with today's date, approved by Rosa (pending): "Draft 4: weekly run brief, from step 17". Change nothing else.
```

**10. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-17-four-part-brief/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. What Ben would need besides the brief to run the week without me.
2. One prompt I changed before pasting it, and why.
3. If I ran the brief in ChatGPT: where the two runs differed, and whether the brief (something it left open) or the app caused it.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. Read [5.4](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/both-ai-vendors/) for what the brief must say differently in ChatGPT.
2. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `brief.md` and every file the brief names, and run it stage by stage, stopping where it says. Download the results into `work/runs/chatgpt/`.
3. Compare each run's control totals with your checked figures, stage by stage, not with Claude's run. Where they differ, was it the brief (something it left open) or the app? Instruction 10 records it in `NOTES.md`.

## Check it

- [ ] **Four parts, one page,** with a "Done when" someone else could test.
- [ ] **The governed source is named,** and the stale file is named as one not to use.
- [ ] **Every step in the brief is a control,** with its policy line quoted and found by you.
- [ ] **The stop is real.** Stage 1 stopped for you before stage 2.
- [ ] **The results are right.** Each stage has a checker report, and its control totals match what you checked before: stage 1 step 03's matches, stage 2 step 04's figures (or step 09's corrected ones), stage 3 step 05's list.
- [ ] **Each iteration changed one part,** and `iterations.md` says which.
- [ ] **The fresh chat matched** your checked figures (if you did instruction 8). Or, where it didn't, you found which part of the brief left it room to differ.

### Good, weak and failed: compare your own work

These examples are made up. Compare your own `brief.md` with them before you tick the boxes above.

**The "Done when" line:**

| | What it says | Why |
| --- | --- | --- |
| ✅ Good | "Done when: every payment in the file has one row, each row is either matched or 'needs a person' with a reason quoting the rows it used, and the summary's total equals the total of the payments file." | Someone else could test every part of it, without asking you what you meant |
| ⚠️ Weak | "Done when the matching is complete and accurate." | "Complete" and "accurate" aren't defined, so the worker decides what they mean |
| ❌ Failed | "Done when Claude says it has finished." | That is the claim, not a test. The brief hands the check to the worker |

**The governed source:**

| | What it says | Why |
| --- | --- | --- |
| ✅ Good | "Credit limits and terms: `customers.csv` only (policy 3.2). Do not use any other file that holds limits or terms, even if it looks newer." | Names the one file that wins, the rule behind it, and what to do with the rest |
| ⚠️ Weak | "Use the latest data." | "Latest" is the worker's guess, and a file's date doesn't make it official |
| ❌ Failed | "Use whatever files are in the folder." | Every file in the folder now counts as true, including old ones |

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Thirteen short work scenarios, written like the exam's: each says how many answers to choose. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 17 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all thirteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 17.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 17.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A brief says: "Summarise our customer complaints." The result is vague. Which part of the brief is most likely missing? *Choose one.*

- **A.** Context: the complaint files and which period they cover
- **B.** Format: whether the summary is a table, bullets or prose
- **C.** Outcome: what exists when it's done, with a "done when" line
- **D.** Constraints: what the summary must leave out or keep private

**2.** Claude's market summary used an old price list instead of this year's. What should change in the brief? *Choose one.*

- **A.** Context: name which source is the authority when they disagree
- **B.** Constraints: add "check every figure and verify each price" as a rule
- **C.** Outcome: add "done when every price in the summary is correct"
- **D.** Format: ask for a table that shows the date beside each price

**3.** A brief produced the right content in the wrong shape (a long essay instead of a table). What is the best next step? *Choose one.*

- **A.** Add more context, so Claude better understands what the essay covers
- **B.** Rewrite the whole brief so every part is clearer than before
- **C.** Switch to a stronger model, which is better at following formats
- **D.** Change only the part that failed, which here is the format

**4.** A complex request asks Claude to clean data, analyse it and write recommendations in one go, and errors in the cleaning spoil the rest. What does the book recommend? *Choose one.*

- **A.** Split it into stages, with a check between each
- **B.** Put it all in one bigger, more detailed prompt
- **C.** Raise the effort so the cleaning gets more care
- **D.** Ask Claude to double-check its cleaning at the end

**5.** A brief says "Write a summary of Q3 sales." Which addition gives it a clear outcome? *Choose one.*

- **A.** "Done when it reads well and covers all the key points of Q3 sales."
- **B.** "Done when it is clear, accurate and professional, and no longer than it needs to be."
- **C.** "Done when: one page with total sales, top three products and change from Q2."
- **D.** "Done when the sales manager has read it and is happy to sign it off for the board."

**6.** A brief must keep personal data out of a report. Which part of the brief holds that rule? *Choose one.*

- **A.** Outcome
- **B.** Constraints
- **C.** Context
- **D.** Format

**7.** Policy requires that a manager approves any discount above 10%. How should the brief treat this? *Choose one.*

- **A.** Name it in the brief as a control the work must include
- **B.** Leave it to the worker's method: it knows the policy
- **C.** Mention it in the review afterwards, if a discount is large
- **D.** Put it in the format section, as a column for approvals

**8.** A result had the right format but used the wrong source. Which TWO steps are best? *Choose two.*

- **A.** Change the context to name the authoritative source
- **B.** Rewrite the outcome and format too, to be on the safe side
- **C.** Switch to a different app and run it there
- **D.** Keep the rest of the brief as is, and rerun

**9.** A big job is split into stages: gather data, analyse, write. Where should checks go? *Choose one.*

- **A.** Only at the end, when the final report can be checked as a whole
- **B.** Between stages, so errors are caught before they spread
- **C.** Only at the start, by checking the data before it is gathered
- **D.** At the end of each day, whatever stage the work has reached

**10.** A team runs the same brief in two apps and gets different results. What is the most useful next step? *Choose one.*

- **A.** Use the result from the app the team trusts more for this work
- **B.** Pick the more detailed result: it covers more ground
- **C.** Compare both against the brief's outcome and the source files
- **D.** Merge the two after a person checks the parts where they agree

**11.** Which line belongs in a brief, as a control rather than a method? *Choose one.*

- **A.** "First open the file, then sort it by date, then total each month"
- **B.** "Hold any invoice over 5,000 for the finance manager's approval"
- **C.** "Think step by step, and take your time before you answer me"
- **D.** "You are an expert accounts clerk with twenty years of experience"

**12.** A brief worked well in a long chat. Why test it again in a fresh chat? *Choose one.*

- **A.** A fresh chat uses a newer model, so its result is a fairer test
- **B.** A fresh chat is faster, so the brief can be tested many more times
- **C.** A fresh chat has more room, so the brief can be made longer there
- **D.** To show the brief carries all it needs, not the earlier turns

**13.** A prompt for a client update keeps producing generic advice that could apply to anyone. What is the most likely cause? *Choose one.*

- **A.** It gives too little context about the situation, data and reader
- **B.** The model's effort setting is too low for a client-facing piece of work
- **C.** It lacks a line telling Claude to avoid being generic in its answer
- **D.** The chat is too long, so the model has stopped reading the prompt

### Answers

<details>
<summary>Open the answers only after you have answered all thirteen</summary>

**1. C.** A vague result usually means the outcome wasn't defined. Context (A), format (B) and constraints (D) matter, but without a "done when" sentence Claude doesn't know what finished looks like. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

**2. A.** When sources conflict, the brief's context must name the authority. A checking rule (B) or a "done when" (C) doesn't say which source, and showing dates (D) displays the problem without fixing it. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

**3. D.** Iterate by changing the part that failed. More context (A), a full rewrite (B) or a model change (C) doesn't target the cause. *Domain 1: Task Definition and Prompting. Read:* [5.2 Iterate: change the part that failed](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/)

**4. A.** Decompose into stages with a check between them, so early errors are caught. A bigger prompt (B), more effort (C) or a check at the end (D) keeps the single-shot risk. *Domain 1: Task Definition and Prompting. Read:* [5.3 Decompose complex requests](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/decompose/)

**5. C.** A "done when" sentence defines the outcome with things you can check. "Reads well" (A), "clear and accurate" (B) and "the manager is happy" (D) can't be checked before review. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

**6. B.** Content rules and limits are constraints. The outcome (A), context (C) and format (D) don't hold what must be left out. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

**7. A.** Steps that policy or law requires are controls the brief names. Leaving it to the method (B) or the review (C) lets it be missed, and a column (D) records an approval without requiring one. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

**8. A, D.** Change the part that failed and rerun; don't change everything (B). A different app (C) doesn't fix the brief. *Domain 1: Task Definition and Prompting. Read:* [5.2 Iterate: change the part that failed](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/)

**9. B.** Decompose with a check between stages. A check only at the end (A) lets early errors spread, the start (C) comes before there is anything to check, and a daily check (D) isn't tied to the stages. *Domain 4: Workflow Design and Integration. Read:* [5.3 Decompose complex requests](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/decompose/)

**10. C.** Judge both against the brief and the sources. Trust (A), detail (B) and agreement, even when a person checks it (D), aren't evidence. *Domain 2: Output Evaluation and Quality Control. Read:* [5.4 Run the brief in your own app](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/both-ai-vendors/)

**11. B.** A brief states controls (limits, approvals, what never happens) and leaves the method to the worker. Step-by-step instructions (A) are method, and a thinking request (C) or a persona (D) doesn't control anything. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

**12. D.** In a long chat, earlier turns may be doing work the brief should do; a fresh chat proves the brief stands alone. The model (A), speed (B) and room (C) aren't the reason. *Domain 1: Task Definition and Prompting. Read:* [5.2 Iterate: change the part that failed](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/iterate/)

**13. A.** Generic output usually means generic input: name the situation, the source data and the reader. Effort (B) doesn't add facts, a request not to be generic (C) still gives none, and a long chat (D) isn't the usual cause. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 17 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md`, `iterations.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-17: four-part brief` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/brief.md`, with its stages
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] `work/iterations.md`, including "Before the brief" and the generic-prompt test
- [ ] `work/runs/` with Claude's run and the fresh run (ChatGPT's run optional)
- [ ] `work/role-contract.md` (Draft 4)
- [ ] **Checked:** every stage's control totals compared by you with your checked figures from steps 03, 04 (or 09) and 05, and stage 1's "needs a person" rows line by line
- [ ] `NOTES.md`: what Ben would need besides the brief, one prompt you changed before pasting it, and why, and how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Chapter 5: The Four-Part Brief](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md)

---

[← Step 16: The Architecture in One Picture](../step-16-architecture/) · [Roadmap](../README.md#roadmap) · [Step 18: The Review Contract →](../step-18-review-contract/)
