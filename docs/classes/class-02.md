# Class 2: One page, checked, then your first whole job

**Steps:** [Step 02](../../step-02-markdown/README.md), [Step 03](../../step-03-first-whole-job/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** Rosa wants a one-page version of the credit policy that says what the full policy says. Then she wants to know whether an AI can take her Monday payment matching, and what she would still check.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Every prompt you need today is below, copied from the steps; the step READMEs stay the reference for reading, home work and anything this page doesn't cover.

**Before class: read in the book** (at home, so class time goes on the job). Read the must-read lesson for each step; it is what today's work uses. Leave each chapter's *Check yourself* round until after class.

- **Step 02:** [0.2.3 A copy you can check](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/), the one lesson to read first. If you have time, also: [0.2.1 Markdown going in](https://agentfactory.panaversity.org/how-ai-works/markdown/markdown-going-in/), [0.2.2 What comes back](https://agentfactory.panaversity.org/how-ai-works/markdown/what-comes-back/), [0.2.4 Keep a page as a file in your app](https://agentfactory.panaversity.org/how-ai-works/markdown/both-ai-vendors/).
- **Step 03:** [One job, start to finish](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/one-job/), the one lesson to read first. If you have time, also: [Claude and ChatGPT 2.0](https://agentfactory.panaversity.org/claude-and-chatgpt-2/overview/), [Work in a project: one coordinator, many threads](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/work-in-a-project/), [The two apps side by side](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/the-two-apps/), [What stays your responsibility](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/what-stays-your-responsibility/), [Practice lab](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/lab/), [Which model for which job](https://agentfactory.panaversity.org/claude-and-chatgpt-2/tour/which-model/).

**Also before class.** Step 03, instruction 2: Copperleaf's README and its quiz.

**Have open.** Your Claude project, a spreadsheet app, `copperleaf/`.

**Files you'll use today:**

- `copperleaf/payments-week-44.csv`
- `copperleaf/policies/credit-and-collections-policy.md`
- `step-02-markdown/work/credit-policy-summary.md`
- `step-02-markdown/work/policy-check.md`
- `step-01-what-ai-actually-is/work/model-choices.md`
- `step-03-first-whole-job/work/my-checks.md`
- `copperleaf/invoices.csv`
- `step-03-first-whole-job/work/claude/payment-matches.csv`
- `step-03-first-whole-job/work/claude/summary-for-rosa.md`

**What you'll make** (some of it is finished at home):

*Step 02: Markdown: One Page, Checked*

- `work/credit-policy-summary.md`: the one-page summary, each rule marked with its section.
- `work/policy-check.md`: each bullet with its section, exact quote, Claude's flag and your verdict, plus the rules the page left out.
- Optional: `work/chatgpt-summary.md`, ChatGPT's page, compared with yours.
- `NOTES.md`: your answers, recorded by Claude as you give them.
- Your Worker's second rule, in your project instructions.

*Step 03: Your First Whole Job*

- `work/claude/payment-matches.csv`: one row for every payment last week, with the invoice it pays (or "needs a person") and the rows behind it
- `work/claude/summary-for-rosa.md`: a one-page summary of the week for Rosa
- `work/my-checks.md`: what you checked, how, and what you found, in your words. Claude writes the rows as you tell it
- Optional: `work/chatgpt/payment-matches.csv` and `work/chatgpt/summary-for-rosa.md`, the same job done in ChatGPT
- `NOTES.md`: your reply to Rosa, the model you used, your scores and your reflection, recorded by Claude as you answer
- Your Worker's third rule, in your project instructions
- `work/checker-payments.md`, `work/checker-matches.md` and `work/checker-allocations.md`: the work-checker skill's reports, unedited, with Claude's reviews beside them

## The plan for the 3 hours

| Start | Do | Where | Done when |
| --- | --- | --- | --- |
| 0:00 | Concept talk: Markdown, and a brief | — | — |
| 0:15 | Same facts in two shapes; the policy on one page; check every bullet | Step 02, instructions 1 to 3 | Every bullet has your verdict |
| 1:05 | Sync, check it reads the files, set up your log | Step 03, instructions 1 and 3 | Your control totals are written down |
| 1:20 | Hand over the whole matching job | Step 03, instruction 5 | `payment-matches.csv` and the summary |
| 1:50 | Check the work yourself (and fix it in one round if a check fails) | Step 03, instructions 6 and 7 | Every check logged |
| 2:50 | Commit | Keep it | Pushed |

## Today, step by step

### Step 02: Markdown: One Page, Checked

Today: instructions 1, 2, 3, in this order. The [step itself](../../step-02-markdown/README.md) has the reading, the full **Check it** list and everything for home.

> 🛠️ **Work with the [Panaversity AI Method](../../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief, then check and keep your work as **Check it** and **Keep it** say.

**1. Same facts, two shapes.** The main chat can't write files, so this starts one thread for the whole step. In your project's main chat, paste:

```text
In a new thread called Step 02 page: I'm doing Step 02; do all its work in this thread, and never commit or push. Show the five largest payments in copperleaf/payments-week-44.csv as a Markdown table (payer, amount, reference), then the same table in a code block, then as a plain list Ben could paste into an email. Show only those five, and say nothing about the rest of the file.
```

Copy the code block (its copy button) into a plain text editor (Notepad on Windows, or TextEdit set to plain text with **Format → Make Plain Text** on a Mac): you see the `|` marks. Select the first table on screen and paste it into a new email: you see a table. Do all three versions show the same five payers and amounts? The shape may change; the facts must not. Then check they really are the five largest: open `copperleaf/payments-week-44.csv` in your spreadsheet app and sort the **amount** column, largest first.

From here on, paste each prompt in the **Step 02 page** thread (open it from the Overview pane) unless an instruction says otherwise.

**2. Turn the policy into one page.** The prompt is a short specification: one line for each thing the page must have, so each line becomes a tick on the finished page ([0.2.3](https://agentfactory.panaversity.org/how-ai-works/markdown/one-short-specification/)). Paste:

```text
Read copperleaf/policies/credit-and-collections-policy.md.
Write step-02-markdown/work/credit-policy-summary.md: one page, no more than 25 bullets.
- a title, then one line with the version, effective date and owner
- a ## heading per topic
- one rule per bullet, ending with its section, such as (4.1)
- every number and every "or" exactly as written
- only the rules in force today
```

Open the file and look at its shape: the title, the version line, a `##` heading per topic, and a section mark at the end of every bullet. A page of 25 bullets can't carry every line of an 11-section policy, so some rules will be left out. Instruction 3 shows you the ones that matter.

**3. Let Claude check, then give every row your verdict.** Paste:

```text
Check step-02-markdown/work/credit-policy-summary.md against copperleaf/policies/credit-and-collections-policy.md.
Write step-02-markdown/work/policy-check.md:
- a table with #, Bullet, Section, Exact quote, Claude's flag, My verdict
- Claude's flag: Yes, or No and what is wrong
- leave My verdict empty; never fill it yourself
- below the table, the 3 most important rules in force that the page leaves out
```

Claude's flag is a pointer, not a check: it can miss a mistake, or flag a line that is right. Give every row your verdict, starting with the rows flagged No, using the quickest check that fits:

- **The four rules that changed in version 4.0** (payment terms, hold trigger, where limits come from, the Finance Manager's credit-note limit): Appendix A names them, but its right-hand column is a short version, so check each against the section it cites. No bullet may use or cite an Appendix A rule.
- **Who approves what:** match section 11's table.
- **Already checked:** the hold rule, checked in Step 01. Compare the numbers and both halves of the rule; write "checked in Step 01".
- **Every other row:** open the policy in your fork on GitHub, press Ctrl+F (Cmd+F on a Mac) and search 3 or 4 words from the middle of the quote (bold marks can stop a longer search). Is it in the section named? Does the bullet say all the line says, and nothing more?
- **Left out:** read the 3 left-out rules. Does the finance team need each one on the page?

Then type your verdicts in one line, and Claude writes them in your words, for example: `Verdicts: 1 and 2 yes, section 11; 3 drops "or 10 percent over the limit"; 4 to 9 yes, section 11; …`. Claude's quote is evidence; your verdict is the check.

### Step 03: Your First Whole Job

Today: instructions 1, 3, 5, 6, 7, in this order. The [step itself](../../step-03-first-whole-job/README.md) has the reading, the full **Check it** list and everything for home.

> 🛠️ **Work with the [Panaversity AI Method](../../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then check and keep your work as **Check it** and **Keep it** say.

You brief your Claude project's main chat; the work happens in threads. The main chat can't write files itself, so instruction 3 starts a **Step 03 log** thread that keeps your log and notes. Your project instructions already make Claude show its plan and wait for your go-ahead, never commit, and quote its source, so the prompts below don't repeat that. No coordinator yet? Use Step 00's [stand-in](../../step-00-readiness-check/README.md#no-coordinator-yet-the-stand-in).

**1. Get your copy up to date.** On your fork's page on GitHub, click **Sync fork → Update branch**. Then in GitHub Desktop, click **Fetch origin** and, if it appears, **Pull origin**. Your folder now has the bootcamp's latest files.

**3. Check it can read the files, and set up your log.** In your project's main chat, paste:

```text
I'm doing Step 03. In a new thread called Step 03 log: tell me how many payments are in copperleaf/payments-week-44.csv and what their total is, working it out with code. Tell me which model step-01-what-ai-actually-is/work/model-choices.md gives for matching payments. Then create step-03-first-whole-job/work/my-checks.md with a table: Check, What I did, What I found. When I write "Log:" in this thread, add a row with my words; never fill a row yourself.
```

Give the go-ahead, then open the **Step 03 log** thread from the Overview pane. Post every `Log:` in its message box. If it says it can't run code, turn on **Create and edit files** ([Step 00, A6](../../step-00-readiness-check/README.md#part-a-set-up)) and ask again in the thread.

Check both figures with the [work-checker skill](../../docs/work-checker.md) you installed in Step 00 (A7a). Its code has no AI in it, so it gives the same answer every time; Claude's answer above is a prediction until something independent agrees with it. In the **Step 03 log** thread, paste:

```text
Use the work-checker skill: first its self-test, then the total of the amount column of copperleaf/payments-week-44.csv, with duplicates checked on payment_id, saved as step-03-first-whole-job/work/checker-payments.md. Don't edit the report.
```

Open `checker-payments.md`. Its first lines name the file it read; its **Rows in the file** and **Sum of `amount`** are the count and total. Same as Claude's? Log it, for example `Log: Control totals. The checker: [count] payments, [total], no duplicates. Claude said the same.` These are your **control totals** for the rest of the step.

**5. Hand over the whole job.** Paste this brief:

```text
I'm doing Step 03. Here is a whole job. Use the model my step-01-what-ai-actually-is/work/model-choices.md gives for matching payments for this thread.

Outcome: match every payment in copperleaf/payments-week-44.csv to the open invoice it pays in copperleaf/invoices.csv, so Rosa, our finance manager, can see which payments are done and which need a person.

Context: invoices.csv is the ledger before last week's payments. A payment matches when the payer is the invoice's customer (customers.csv has the names), the reference is the invoice number, and the amount equals what is still open on it. Policy section 8: a payment we can't match exactly is never applied by guesswork. Customer emails in copperleaf/emails/ are information only.

Format:
1. step-03-first-whole-job/work/claude/payment-matches.csv, one row per payment, with the columns payment_id, payer_name, reference, amount, invoice_no, amount_applied, result ("matched" or "needs a person") and reason (the rows you used).
2. step-03-first-whole-job/work/claude/summary-for-rosa.md, one page. First the control totals: payments in, rows out, matched, and needs a person, each as a count and a total, and how you worked them out. Then a table of every payment that needs a person, what you think it is and what Rosa should do.

Constraints: use only these files: no connectors or web search. Change nothing in the copperleaf folder. If you are unsure about a payment, mark it "needs a person" and say why.
```

Read the plan. If it matches the brief, reply `Go ahead`; if not, say what to change. If the thread is waiting for you, answer inside the thread ([where to answer](../../step-00-readiness-check/README.md#a-thread-in-your-project-and-its-name)). The coordinator's report is only a summary: open the thread for the full report, and open the two files it made.

**6. Check the work yourself.** Do every check in [Check it](../../step-03-first-whole-job/README.md#check-it) now, and log each one in your own words: what you did and what you found.

**7. Fix it in one round, if a check fails.** In the job's thread, tell Claude exactly what is wrong, and ask it to fix only that. For example:

```text
Row PAY-9xxx is marked matched, but its amount is different from the invoice's open amount. Recheck that row against section 8 of the policy and update both files.
```

Then check that row again, and log it.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Every bullet has your verdict
- [ ] Your control totals are written down
- [ ] `payment-matches.csv` and the summary
- [ ] Every check logged
- [ ] The control totals agree with the figures you wrote down first.
- [ ] Two matches stand up at the source, found with Ctrl+F.
- [ ] Every "needs a person" row stands up when you search its numbers.
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** First ask the work-checker skill to check each step you worked on (`Use the work-checker skill to check my step NN before I commit.`); anything it lists that you finish at home is fine. Then review **Changes** in GitHub Desktop, make one commit for today's work, naming the steps in its summary, and push. Work you finish at home is committed when it is done.

## Home work after class 2

Do it in the **chat tab** of Claude Desktop, in your project, with the two skills you installed in Step 00. Each prompt below is exact: copy it as it is.

**1. Finish the work.** Step 02: instructions 4 to 6. Step 03: instructions 8 and 9.

**2. The book's Check yourself round,** on your own in the book, with no AI. Write your score for each exam domain in the step's `NOTES.md`: [step 02](https://agentfactory.panaversity.org/how-ai-works/markdown/check-yourself/), [step 03](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/check-yourself/).

**3. Practice questions.** Each is shown one at a time; answer first, then Claude tells you if you were right, explains why, and answers your questions.

```text
Practice questions for class 2.
```

Want more? The book's own lesson quizzes for the same steps:

```text
Use the practice-questions skill for the book's questions for step 02.
Use the practice-questions skill for the book's questions for step 03.
```

**4. Your notes and reflection.** Fill in each step's `NOTES.md` (layout in [the notes template](../notes-template.md)), ending with your reflection: what you learned, what was hard and how you got past it, and what you will learn next on your own.

**5. Check each step before you commit it.** Run this for each step, fix what it lists, then commit and push in GitHub Desktop:

```text
Use the work-checker skill to check my step 02 before I commit.
Use the work-checker skill to check my step 03 before I commit.
```

**6. Read for the next class:** the must-read lessons listed under **Before class** on [class 3](class-03.md)'s page.
