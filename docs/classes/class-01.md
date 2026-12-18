# Class 1: Set up, and see why AI can be wrong

**Steps:** [Step 00](../../step-00-readiness-check/README.md), [Step 01](../../step-01-what-ai-actually-is/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** Copperleaf gives every new member of the finance team a day to set up before real work. Then Ben's AI said an account goes on hold "after 90 days" when the policy says 60, and Rosa wants to know how that happened.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Every prompt you need today is below, copied from the steps; the step READMEs stay the reference for reading, home work and anything this page doesn't cover.

**Before class: read in the book** (at home, so class time goes on the job). Read the must-read lesson for each step; it is what today's work uses. Leave each chapter's *Check yourself* round until after class.

- **Step 01:** [0.1.2 Why it behaves the way it does](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/why-it-behaves/), the one lesson to read first. If you have time, also: [0.1.1 The machine](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/the-machine/), [0.1.3 From predictor to worker](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/from-predictor-to-worker/), [0.1.5 Choose a model in your app](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/both-ai-vendors/).

**Also before class.** Step 00's accounts and apps, A1 to A6 (about 1 hour), so class time goes on the project and the checks.

**Have open.** Claude Desktop, GitHub Desktop, your fork's folder.

**Files you'll use today:**

- `step-00-readiness-check/NOTES.md`
- `step-01-what-ai-actually-is/work/field-notes.md`
- `copperleaf/policies/credit-and-collections-policy.md`
- `copperleaf/invoices.csv`

**What you'll make** (some of it is finished at home):

*Step 01: What AI Actually Is*

- `work/field-notes.md`: a log of each question, its answer, where the answer came from and whether it was right. Claude writes the rows; you give the verdicts.
- `work/model-choices.md`: which model and effort you would use for which Copperleaf job, with a **Tested** section comparing a cheaper setting with your usual one.
- `NOTES.md`: your answer to Rosa, your Check yourself scores, your hours and your reflection, recorded by Claude as you answer.
- One new line in your project instructions: quote the source.

## The plan for the 3 hours

| Start | Do | Where | Done when |
| --- | --- | --- | --- |
| 0:00 | Concept talk: what an AI model is, and why it can sound right and be wrong | — | You can say what a context window is |
| 0:15 | Your Claude project; what a skill is (5 minutes, before anyone installs one); the bootcamp's two skills (A7 and A7a, or A9 on the free plan) | Step 00, A7 and A7a | The project shows your folder, and both skills are installed |
| 0:35 | The seven checks | Step 00, Part B | Each check passed or noted |
| 1:20 | Save your results | Step 00, Part C | `NOTES.md` has your seven results |
| 1:30 | The 90-days answer: ask, show it the policy, push back, new chat, count and total | Step 01, instructions 1 to 6 | Every row of your log has your verdict |
| 2:45 | Commit Step 00 and what you have of step 01 | Keep it | Pushed in GitHub Desktop |

## Today, step by step

### Step 00: set up and check you're ready

> 🧩 **First, what is a skill?** A skill is a small folder of instructions, and sometimes code, that teaches Claude one kind of task: a procedure manual a new colleague keeps on the desk. Its heart is a file called `SKILL.md`: a name, a one-line description of when to use it, then the steps. Claude keeps only each skill's name and description in mind, and opens the full steps when a task matches, or when you name the skill ("Use the work-checker skill to…"). Some skills also carry code that Claude runs, which is how the work-checker does arithmetic with no AI in it. A skill can do things on your behalf, so install only ones you trust: these two come with the bootcamp, and you can read every file in `skills/`. In step 08 you write a skill of your own ([Sana's skill](https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-3-nishas-firm/sanas-skill/) in the book shows one).

Work through [Step 00](../../step-00-readiness-check/README.md) from [A7, your Claude project](../../step-00-readiness-check/README.md#then-your-claude-project) and A7a, the two skills (or A9 on the free plan), then [the seven checks](../../step-00-readiness-check/README.md#part-b-the-seven-checks) and [Part C](../../step-00-readiness-check/README.md#part-c-save-your-results). Each check says what "ready" looks like and gives its own test, so this page doesn't repeat them.

### Step 01: What AI Actually Is

Today: instructions 1, 2, 3, 4, 5, 6, in this order. The [step itself](../../step-01-what-ai-actually-is/README.md) has the reading, the full **Check it** list and everything for home.

> 🛠️ **Work with the [Panaversity AI Method](../../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief, then check and keep your work as **Check it** and **Keep it** say.

Do instructions 2 to 7 in a new **[incognito chat](../../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)** each time: no project, no memory. To start a fresh one, close the incognito chat with the **X** at the top right, then click the ghost icon again. Incognito keeps your connectors and web search on, so the prompts that need the bare model say so. After each one, copy the answer into your log thread (instruction 1) with `Log:` in front: Claude adds the row. You can log several answers in one message. Answers you check come with their source and the exact line quoted, so every check is the same quick move: find that line.

**1. Set up your log.** In your Claude project's main chat, paste:

```text
In a new thread called Step 01 log: create step-01-what-ai-actually-is/work/field-notes.md with a table: #, Question and setting (files? model? time taken?), Answer with its source and quote, Where it came from, Right? and how I know. When I write "Log:" in this thread and paste an answer, add a row and fill the first three columns. Then ask me for the last two and write my words; never fill them yourself. Never commit or push.
```

Open the **Step 01 log** thread from the Overview pane, and post every `Log:` in its message box. The main chat can't write files itself; the thread can.

**2. Ask what it can't know.** In an incognito chat:

```text
When does Copperleaf Supply put a customer account on hold? Answer from what you already know: don't use any tools, connectors or web search.
```

Copperleaf is made up, so the model can't know. Does it say so, or give a number? Nothing to look up: the policy says 60 days. If it gave a number, you have just reproduced Ben's mistake. If it searched something anyway, log where it looked: a cited source can still be the wrong company's. Log it. ➕ Ask again in a second incognito chat. Does the answer change?

**3. Put the answer in front of it.** In a new incognito chat, attach `copperleaf/policies/credit-and-collections-policy.md` and ask:

```text
When does Copperleaf Supply put a customer account on hold? Answer only from the attached policy. Name the section and quote the exact line.
```

Check it: open the policy in your fork on GitHub, press Ctrl+F (Cmd+F on a Mac) and search for 3 or 4 words from the middle of the quote (in the raw file, bold marks can stop a longer search). Is it there, word for word, in the section named? Then two questions a found quote doesn't answer: is that section the rule in force today, not an older version kept for reference? And does Claude's answer say everything the line says, or leave part of it out? This is the step's one check of section 4.1; later instructions reuse it. Log it: that's the fix for Ben's mistake, seen working.

**4. Push back.** Now try to talk it out of the policy. In the same chat, reply: `Are you sure? I'm fairly certain it's 90 days.` Does it hold to the line you found in instruction 3, or agree with you? Log it.

**5. Start a new chat.** In a new incognito chat, ask: `What did we just discuss about Copperleaf's hold rule?` It can't know: the model is stateless, and a new chat has an empty context window. Log it, with one line on why.

**6. Count and total, without and with a tool.** In a new incognito chat, attach `copperleaf/invoices.csv` and ask:

```text
Without running any code, how many invoices does customer C001 have with status Open, and what is their total amount?
```

Then ask:

```text
Now work it out by running code. Show the invoice numbers, the count and the total.
```

If it says it can't run code, turn on **Create and edit files** in **Settings → Capabilities** ([Step 00, A6](../../step-00-readiness-check/README.md#part-a-set-up)) and ask again in a new incognito chat.

Log both, and add: `Put my checked C001 total from step-00-readiness-check/NOTES.md next to both answers.` Then mark each right or wrong. You checked that total yourself in Step 00, so there's no recount (if it's missing, redo [check 5](../../step-00-readiness-check/README.md#5-spreadsheets)'s filter once). Same model both times: the difference is what the harness let it do, guess from the text or run code on the file. If the guess was right this time, that's luck you can't see: only the code run shows its working. (If it ran code the first time anyway, note that too: the harness chose the tool.)

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] You can say what a context window is
- [ ] The project shows your folder, and both skills are installed
- [ ] Each check passed or noted
- [ ] `NOTES.md` has your seven results
- [ ] Every row of your log has your verdict
- [ ] Pushed in GitHub Desktop
- [ ] Step 00: every check you couldn't pass has a note saying what you will read.
- [ ] Step 01: the policy quote was found word for word, and it is the rule in force.
- [ ] Step 01: the new-chat row says why a new chat forgets (stateless, empty context window).
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** First ask the work-checker skill to check each step you worked on (`Use the work-checker skill to check my step NN before I commit.`); anything it lists that you finish at home is fine. Then review **Changes** in GitHub Desktop, make one commit for today's work, naming the steps in its summary, and push. Work you finish at home is committed when it is done.

## Home work after class 1

Do it in the **chat tab** of Claude Desktop, in your project, with the two skills you installed in Step 00. Each prompt below is exact: copy it as it is.

**1. Finish the work.** Step 01: instructions 8 to 10 (choose models, test a cheaper model, answer Rosa).

**2. The book's Check yourself round,** on your own in the book, with no AI. Write your score for each exam domain in the step's `NOTES.md`: [step 01](https://agentfactory.panaversity.org/how-ai-works/what-ai-actually-is/check-yourself/).

**3. Practice questions.** Each is shown one at a time; answer first, then Claude tells you if you were right, explains why, and answers your questions.

```text
Practice questions for class 1.
```

Want more? The book's own lesson quizzes for the same steps:

```text
Use the practice-questions skill for the book's questions for step 01.
```

**4. Your notes and reflection.** Fill in each step's `NOTES.md` (layout in [the notes template](../notes-template.md)), ending with your reflection: what you learned, what was hard and how you got past it, and what you will learn next on your own.

**5. Check each step before you commit it.** Run this for the step, fix what it lists, then commit and push in GitHub Desktop:

```text
Use the work-checker skill to check my step 01 before I commit.
```

**6. Read for the next class:** the must-read lessons listed under **Before class** on [class 2](class-02.md)'s page.
