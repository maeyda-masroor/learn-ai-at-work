# Step 11: AI Fluency: The 4Ds

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Practise the four skills of working with AI: Delegation, Description, Discernment and Diligence. Before you hand over Copperleaf's weekly reminder job, you write a 4D plan for it: what to delegate, how to describe it, how you will judge the result, and what you stay responsible for. Then you run the job and compare what happened with your plan.

> 🍃 **Copperleaf's ask:** Ben wants to hand the weekly reminder list to an AI. Rosa says yes, but only after she has seen a plan for how it will be done and checked.

> ⏱️ **About 3 to 4 hours**, including the reading. Good places to pause: after instruction 4, after instruction 7, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 1½ to 2½ hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part and the instruction marked ➕ (5), and do everything else. Read [0.3.2 The four Ds](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/the-four-ds/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 6.** In class: instructions 1 to 4, 6 and 7. At home: instruction 8, the must-read lesson, the Check yourself round, the practice questions and the Finish. Skip the ➕ instructions ([class 6 workspace](../docs/classes/class-06.md); [how the semester edition works](../docs/semester-edition.md)).

> 🚀 **On the fast track?** Do the Check yourself round first. If you score 80 percent or better in every domain, do only instructions 1 to 4 and 6 to 8, and write `Fast track` and your scores at the top of `NOTES.md` ([how the fast track works](../README.md#fast-track-for-experienced-professionals)).

> 🎯 **The AI skill in this step:** planning a delegated job with the 4Ds (Delegation, Description, Discernment and Diligence) before you run it, then comparing what happened with your plan. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`. Your checked figures are in `step-04-three-deliverables/work/claude/figures.csv`. If your step 04 figures didn't pass their checks, use the checked copy in [`step-05-behind-the-screen/start/figures.csv`](../step-05-behind-the-screen/start/figures.csv) instead, and say so in `NOTES.md`.

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [0.3.1 Three ways to work with AI](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/three-ways/): automation, augmentation and agency.
- [0.3.2 The four Ds](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/the-four-ds/): the four skills behind every step after this one.
- [0.3.3 Putting the 4Ds together](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/putting-them-together/): using all four on one job.
- [Lab 0.3: Your 4D plan, before the run](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Check yourself](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

The AI Fluency Framework names four skills: **Delegation** (what the AI may do, and what waits for a person), **Description** (what it hands back, and how), **Discernment** (who checks the result, when, and against what) and **Diligence** (what may go in, who is told AI was involved, and who signs). In a chat, you do them as you go. When the AI works alone, there is no "as you go": every D must be decided **before the first run**, because nobody is there to decide it during the run.

Ben's reminder list is exactly that kind of job. A 4D plan, written first, is what Rosa is asking for. It is also the seed of almost everything in Part II: the brief, the review contract, the limits and the sign-off.

## What you will learn

- The three ways of working with AI (automation, augmentation and agency), and how to tell them apart.
- The four Ds, and when each is done when the AI works alone.
- How to write a 4D plan before a run.
- How to test one line of the plan, and compare the run with the plan.

## What you will make

- `work/4d-plan.md`, written and committed **before** the run
- `work/reminder-list.md`: the reminder list from the run
- `work/plan-vs-run.md`: what the run did against each line of the plan, and what you would change
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: how you sorted the three jobs, the Description test, and how the two apps compared (if you did the optional ChatGPT part)
- `work/checker-report.md`: the checker's report, unedited, with Claude's review beside it

## Key concepts

- **Automation, augmentation, agency:** the AI does a task you describe; you and the AI think together; the AI works alone on tasks still to come.
- **Delegation:** deciding what the AI may do alone, and what waits for a person.
- **Description:** saying what the AI hands back, in what form, and what it does when something is missing.
- **Discernment:** judging the result: who checks it, when, and against what.
- **Diligence:** taking responsibility: what may go in, who is told AI was involved, and who signs.

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold seven rules, so the prompts don't repeat them: a job report opens with its control totals (rule 3) and the work only drafts (rule 5). Log every check as you go: type `Log:` in your Step 11 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 11 thread and its log.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 11". In it, create step-11-ai-fluency/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself.
```

Open the thread. Paste every prompt below there, unless a prompt says otherwise.

**2. Sort three jobs.** Paste:

```text
Quiz me, one at a time, on which way of working each of these Copperleaf jobs is: automation (the AI does a specific task I describe), augmentation (we think it through together) or agency (the AI works alone, on tasks still to come). After each answer, tell me in one line whether I'm right and why.
1. "Turn this list of payments into a table sorted by amount."
2. "Help me work out why Harbourline's balance doesn't match their statement." We go back and forth.
3. "Every Monday morning, make the list of payment reminders due this week and leave it for Ben." Nobody watches it run.
```

Then ask the thread: `Write my three answers, in my words, and whether each was right, under "Three jobs" in step-11-ai-fluency/NOTES.md.`

**3. Write the 4D plan, before the run.** Paste:

```text
Help me write a 4D plan for job 3: every Monday morning, an AI makes the list of payment reminders due that week for Copperleaf, from the latest checked figures and copperleaf/policies/credit-and-collections-policy.md section 5, and leaves it for Ben. Nobody watches it run.

Ask me about one D at a time, and wait for my answer:
- Delegation: what may the AI do alone, and what waits for a person?
- Description: what does it hand back, in what form, and what does it do when the figures don't show something, such as a due date, or an invoice is disputed?
- Discernment: who checks the list, when, and against what?
- Diligence: what data may go in, who is told an AI made the list, and who signs before any reminder is sent?
For each D, also ask when it is done: before the first run, after each run, or throughout. Use my words and add no lines of your own. Then save the plan as step-11-ai-fluency/work/4d-plan.md, a table with the columns D, Line and When.
```

Answer each question in your own words.

**4. Commit the plan before the run.** In GitHub Desktop, commit `work/4d-plan.md` on its own, with the summary `step-11: 4D plan, before the run`, and push. Its date in your history now comes before the run's.

**➕ 5. Test the Description line.** Open an incognito chat in Claude (the ghost icon at the top of a new chat; see [Finding things in the apps](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)) so memory can't help, attach `step-04-three-deliverables/work/claude/figures.csv` and the policy, and paste your plan's Description line followed by:

```text
Which invoices need a reminder this week, as of Monday 2 November 2026, and at which stage of the policy's section 5.1?
```

Then do the same in a second incognito chat **without** your Description line. Back in your Step 11 thread, `Log:` both answers: what did the line change?

**6. Run the job.** Back in your project thread, paste:

```text
Do the job in step-11-ai-fluency/work/4d-plan.md exactly as the plan describes, as of Monday 2 November 2026, using step-04-three-deliverables/work/claude/figures.csv and the policy. Save the list as step-11-ai-fluency/work/reminder-list.md. At the top, say which files you used.
```

**7. Check the run, then compare it with the plan.** This is the same job as step 05's reminder list, so you don't work out any stage again: you compare with the list you checked there. `Log:` each move.

1. **Control totals and every line, with the [work-checker skill](../docs/work-checker.md).** Ask the thread to run the skill's `compare` on this list and your checked `step-05-behind-the-screen/work/reminder-list-run-1.md`, matched on invoice number, comparing the amount and the stage, saved as `work/checker-report.md`.
2. **The exceptions.** Look into each one the report lists, against section 5.1. No exceptions means the same invoices, amounts and stages as the list you checked.
3. **The plan's own lines.** Find what the run did with the disputed invoice and with sending: does it match your Delegation and Description lines?

Then paste:

```text
Make step-11-ai-fluency/work/plan-vs-run.md: one row per line of the 4D plan, with what the run actually did for that line. Then ask me, row by row, whether it was kept and what I'd change, and write my words in the columns "Kept?" and "What I'd change". Never fill those in yourself.
```

**8. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-11-ai-fluency/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. If I did instruction 5: what the Description line changed. Ask me; don't answer for me.
2. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
3. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
4. What I learned.
5. What was hard, and how I got past it.
6. What I'll learn next on my own.
```

## Optional: repeat it in ChatGPT

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. Do instruction 5's Description test in ChatGPT too, using a Temporary Chat (so memory can't help), with and without the line.
2. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `work/4d-plan.md`, `figures.csv` and the policy, and run the job with the prompt from instruction 6. Save its list as `work/chatgpt-reminder-list.md`.
3. Check it the same way, and in `NOTES.md` compare it with Claude's list, line by line of the plan.

## Check it

You logged these as you went, so this is one read of `work/my-checks.md` and `work/plan-vs-run.md`.

- [ ] **The plan came first.** In GitHub Desktop's **History**, the commit with `4d-plan.md` is earlier than the one with `reminder-list.md`.
- [ ] **Every D has a "when",** and **Delegation keeps sending with a person:** the AI drafts only, and a person signs (policy 5.3).
- [ ] **The list is right.** The checker's report is saved, its control totals equal your step 05 totals, and every invoice and stage matches your checked step 05 list, or the difference is settled against section 5.1.
- [ ] **The run kept to the plan.** `plan-vs-run.md` has your verdict on every line, in your words.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

The list should be the same as step 05's: **12** invoices, **14,795.91**, with the stages in [step 05's answer](../step-05-behind-the-screen/README.md#check-it). The three jobs: 1 is automation, 2 is augmentation, 3 is agency.

</details>

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Twelve short work scenarios, written like the exam's: each says how many answers to choose. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 11 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all twelve on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 11.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 11.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A recruiter asks Claude to draft interview questions while she adds her own and edits Claude's, back and forth. Which way of working is this? *Choose one.*

- **A.** Automation: Claude carries out a task she has fully described
- **B.** Agency: Claude works on its own on tasks still to come
- **C.** Delegation: she hands Claude the authority to decide alone
- **D.** Augmentation: she and Claude think the task through together

**2.** A finance lead delegates expense report checks to Claude. Which TWO decisions belong to Delegation and Discernment in the 4Ds? *Choose two.*

- **A.** What Claude may approve alone, and what waits for a person
- **B.** Which expense categories the report groups its totals under
- **C.** How the report is worded so staff can read it quickly
- **D.** Who checks the result, when, and against what

**3.** Claude keeps returning summaries without saying when a document was missing. Which D is weak, and what is the fix? *Choose one.*

- **A.** Description: say what to return, and what to do when input is missing
- **B.** Discernment: have a person check every summary before it is used
- **C.** Delegation: let Claude decide alone when a document can be skipped
- **D.** Diligence: add a sign-off line naming who approved each summary

**4.** Before a team sends AI-drafted client letters, who is told AI was involved and who signs is still undecided. Which D is this? *Choose one.*

- **A.** Description
- **B.** Delegation
- **C.** Diligence
- **D.** Discernment

**5.** A support lead sets up Claude to answer routine tickets overnight using approved replies, with no person in the loop. Which way of working is this? *Choose one.*

- **A.** Agency
- **B.** Automation
- **C.** Augmentation
- **D.** Delegation

**6.** A team asks Claude to format a list of names into a table. Which way of working is this? *Choose one.*

- **A.** Agency
- **B.** Augmentation
- **C.** Diligence
- **D.** Automation

**7.** Which request shows strong Description? *Choose one.*

- **A.** "Make the overdue report the same way as last month, but tidier and quicker."
- **B.** "You are an expert credit controller. Produce a thorough, accurate overdue report."
- **C.** "Table customer, amount and days overdue; list any with no due date separately."
- **D.** "Help me with the overdue report, and ask me questions if anything is unclear."

**8.** A team uses all four Ds on one job. Which TWO belong to Diligence? *Choose two.*

- **A.** Choosing the table's columns and their order
- **B.** Picking the model and effort for the job
- **C.** Deciding what data may go into the tool
- **D.** Deciding who signs before the result is used

**9.** A manager reviews Claude's draft only by asking "does this look right?" Which D needs strengthening? *Choose one.*

- **A.** Description: say what form the draft should come back in
- **B.** Discernment: say who checks, when and against what
- **C.** Delegation: limit what Claude may decide on its own
- **D.** Diligence: record who signs the draft off before use

**10.** A firm lets Claude approve small refunds alone but routes larger ones to a person. Which D is this? *Choose one.*

- **A.** Diligence
- **B.** Discernment
- **C.** Description
- **D.** Delegation

**11.** A team writes its 4D plan and commits it before the run. Why does the timing matter? *Choose one.*

- **A.** So Claude can read the plan as its instructions while it runs the job
- **B.** So the plan can be updated afterwards to match what the run produced
- **C.** So the run can be compared with a plan made before seeing the result
- **D.** So the plan is short enough to fit in the model's context window

**12.** Before the full run, how can a team test that the Description line of its plan says what it means? *Choose one.*

- **A.** Give it to a fresh chat with a small sample, and compare with the intent
- **B.** Read it aloud and ask if anyone finds it confusing
- **C.** Ask Claude in the same chat to rate the Description line out of ten for clarity
- **D.** Run the full job, then judge the Description line by how the results turned out

### Answers

<details>
<summary>Open the answers only after you have answered all twelve</summary>

**1. D.** Thinking together on a task, back and forth, is augmentation. Automation (A) is the AI doing a described task, agency (B) is the AI working alone on tasks still to come, and delegation (C) is one of the 4Ds, not a way of working. *Domain 4: Workflow Design and Integration. Read:* [0.3.1 Three ways to work with AI](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/three-ways/)

**2. A, D.** Delegation is what the AI may do alone; Discernment is judging the result. Report categories (B) and wording (C) are Description: how the result comes back. *Domain 4: Workflow Design and Integration. Read:* [0.3.2 The four Ds](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/the-four-ds/)

**3. A.** Description covers what to hand back and what to do when something is missing. Checking (B) catches the gap after the fact, more authority (C) makes it worse, and a sign-off (D) is about responsibility, not the request. *Domain 1: Task Definition and Prompting. Read:* [0.3.2 The four Ds](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/the-four-ds/)

**4. C.** Diligence is taking responsibility: what may go in, disclosure, and who signs. Description (A) is the request, Delegation (B) is what the AI does alone, and Discernment (D) is judging the result. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [0.3.2 The four Ds](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/the-four-ds/)

**5. A.** AI working alone on tasks still to come is agency, and it needs the most control. Automation (B) is a described task a person starts, augmentation (C) is working together, and delegation (D) is one of the 4Ds. *Domain 4: Workflow Design and Integration. Read:* [0.3.1 Three ways to work with AI](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/three-ways/)

**6. D.** A described, bounded task that the AI does is automation. It isn't ongoing work on future tasks (A), nobody thinks it through together (B), and Diligence (C) is one of the 4Ds. *Domain 4: Workflow Design and Integration. Read:* [0.3.1 Three ways to work with AI](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/three-ways/)

**7. C.** Description says what comes back, in what form, and what to do when something is missing. Last month (A) relies on memory, a persona (B) names no result, and D leaves the result undefined. *Domain 1: Task Definition and Prompting. Read:* [0.3.2 The four Ds](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/the-four-ds/)

**8. C, D.** Diligence covers what goes in, disclosure and sign-off. Columns (A) are Description, and picking the model (B) is setting up the work, not taking responsibility for it. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [0.3.3 Putting the 4Ds together](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/putting-them-together/)

**9. B.** Discernment is judging the result against something definite, and "does this look right?" has nothing to judge against. Description (A), Delegation (C) and Diligence (D) cover other parts of the job. *Domain 2: Output Evaluation and Quality Control. Read:* [0.3.2 The four Ds](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/the-four-ds/)

**10. D.** Deciding what the AI may do alone, and what goes to a person, is Delegation. The others are disclosure and sign-off (A), judging results (B) and describing the request (C). *Domain 4: Workflow Design and Integration. Read:* [0.3.2 The four Ds](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/the-four-ds/)

**11. C.** A plan fixed before the run is an honest yardstick; one written after drifts to fit the result (B). The plan is for the people (A), and length (D) isn't the reason. *Domain 4: Workflow Design and Integration. Read:* [Lab 0.3: Your 4D plan, before the run](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/lab/)

**12. A.** A fresh chat with a small sample shows what the words alone produce, before the job depends on them. Reading it aloud (B) and a rating (C) are opinions about the words, and testing on the full run (D) is too late. *Domain 1: Task Definition and Prompting. Read:* [Lab 0.3: Your 4D plan, before the run](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/lab/)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 11 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed. Reading `my-checks.md`, `plan-vs-run.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-11: run and comparison` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/4d-plan.md`, committed before the run
- [ ] `work/reminder-list.md` and `work/plan-vs-run.md`
- [ ] Optional: `work/chatgpt-reminder-list.md`
- [ ] `work/my-checks.md`: every check, with your result on each
- [ ] **Checked:** the list's control totals and stages compared with your checked step 05 list, and the plan's date before the run's in your history
- [ ] `NOTES.md`: how you sorted the three jobs, what the Description test showed (if you did it), and how the apps compared (if you did the optional ChatGPT part)
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Chapter 0.3: AI Fluency](https://agentfactory.panaversity.org/how-ai-works/ai-fluency/overview/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), section 5

---

[← Step 10: The Big Picture: From Chatbot to AI Worker](../step-10-the-big-picture/) · [Roadmap](../README.md#roadmap) · [Step 12: Critical Thinking and Judgment →](../step-12-critical-thinking/)
