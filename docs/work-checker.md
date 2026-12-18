# The work-checker skill

From step 03 on, you check your work with the bootcamp's **work-checker skill**. You install it once, in Step 00, and then ask for it by name in any thread.

The skill has two halves, and it keeps them apart:

- **Code that does the arithmetic.** A small program inside the skill counts rows, adds up columns, compares two lists, works out ages from due dates, checks payment matches and finds where each figure in a document comes from. It has no AI in it, so the same files always give the same numbers, to the cent. A model predicts numbers; the code computes them.
- **Claude, reading the words.** Claude looks into each exception the code found, then checks what code can't: the policy each row depends on, the edges of a rule, who may approve what, whether each claim has a source and each quote is really in the file, and whether the reader gets what they need. Every finding comes with a quote and where it is, so you can find it yourself with Ctrl+F (Cmd+F on a Mac).

You get two files: the code's report, saved unedited, and Claude's review, which lists the code's exceptions, Claude's leads and the decisions left to you. **You** look into each one, decide, and log what you found in `work/my-checks.md`. The skill never fixes your work and never tells you it is right.

You first use it in step 03, to check the count and total of a week's payments: your **control totals**. In step 05 you test it the way you would test any new tool: you plant two mistakes in a copy of a list and see that it finds them.

## Install it (once, in Step 00)

The skill comes ready to install: `skills/work-checker-skill.zip` in your bootcamp folder. Don't unzip it.

> 💻 **Already installed in the Code tab.** Your fork also carries both skills ready to use in `.claude/skills/` (a hidden folder; on a Mac press Cmd+Shift+. in Finder to see it). Claude Code, and the **Code** tab of Claude Desktop, load skills from there whenever they work in your folder, so if you use the Code tab you upload nothing: go straight to the test in 4. The chat tab doesn't load skills from that folder, so there upload the zips as in 2.

1. **Turn on code execution**, if it isn't on already: in Claude Desktop, open **Settings → Capabilities** and turn on **Create and edit files** (some versions call it **Code execution and file creation**). Skills need it.
2. **Upload the skill.** In the Claude Desktop sidebar, click **Plugins**, then **Add**, then **Upload plugin**, and choose `skills/work-checker-skill.zip` from your bootcamp folder. It appears under **Your plugins**.
   - If your sidebar shows **Customize** instead of **Plugins**: open **Customize → Skills**, click **+**, then **Create skill**, then **Upload a skill**, and choose the same zip.
3. **Check it is switched on** in your list of skills.
4. **Test it.** In a new chat in your bootcamp project, type:

   ```text
   Use the work-checker skill to run its self-test, and tell me how many tests passed.
   ```

   Claude runs the code on made-up files with planted mistakes. All 18 tests should pass. If any fails, or Claude says it can't run code, check step 1 and try again; if it still fails, ask in an issue.

On a **Team or Enterprise** plan, the organization's owner may need to allow skills and code execution first. Skills work on the **free plan** too.

The steps are the same on claude.ai in a browser. Anthropic's help page is [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) (checked 15 December 2026); if the menus have moved, follow it.

**When the bootcamp updates the skill** (you'll see `skills/work-checker-skill.zip` change when you sync your fork), remove the old one from your skills and upload the new zip.

**The book is on the web.** When a check needs a book lesson, the skill reads it from `https://agentfactory.panaversity.org/`; there is no book folder on your computer. Allow that site in **Settings → Capabilities** (Step 00, A7a).

## Use it

Ask for it by name, in your step's thread, in plain words. Say what to check, against what, and where to save the reports. For example:

```text
Use the work-checker skill to check step-05-behind-the-screen/work/reminder-list-run-1.md against my checked step-05-behind-the-screen/start/figures.csv, keeping only the rows with days_overdue of 7 or more that aren't disputed, matched on invoice number and amount open. Save the code's report as step-05-behind-the-screen/work/checker-run-1.md and your review beside it. Don't fix anything.
```

Each step's prompt already says this for you. Then:

1. **Open the code's report.** Its first lines name the files it read and the filters it used, and its last section lists each file's size and line count. If it checked something else, ask again. Never accept a code report that has been edited: ask for it to be run again instead.
2. **Open Claude's review.** Start with the code's exceptions, then Claude's leads. Find each quote in its file yourself. A lead you can't find in the file is not a finding.
3. **Decide and log.** For each exception and lead, decide what is right, and type `Log:` with what you found so Claude adds it to `work/my-checks.md`. Tick its box in the review.

"None found" in the code's report means the arithmetic agrees. It never means the work is right: the policy, the edges and the reader are still yours.

## Check your home work, right after you do it

Much of each step is done at home, in the chat tab of Claude Desktop. Check it there as soon as you finish, before you commit:

- **Your practice questions** have their own skill: see [The practice-questions skill](practice-questions.md).
- **The whole step.** Type `Use the work-checker skill to check my step 05 before I commit.` The code lists anything missing or not filled in: a file the step asks for, a log row with no result, an answer in `NOTES.md` (route, hours, Check yourself scores, Reflection), or a checker report someone changed after it was saved. Claude then looks for the evidence of each item in **Check it** and the submission checklist, and saves the code's report as `work/step-check.md` and its own review beside it as `work/step-check-review.md`. In the chat you get four short parts: **Passed**, **To look into**, **Your decisions** and **Ready to commit**. Fix what it finds yourself, then commit.

The skill never fixes your work, never writes a log result or a note for you, and never grades you: your grade comes from the grader and the rubric.

## What it can do

| Ask it to… | The code works out | Claude then checks |
| --- | --- | --- |
| Check a total | Rows, the sum, duplicates and blanks, totals by group | Which rows *should* be there, from the policy |
| Compare two lists | What is missing, extra, doubled or changed | Which file is right for each difference, and why |
| Check ages and stages | Days overdue and age bands, worked out again from the due dates | The edges of each rule (a stage, a hold, a dispute) |
| Check payment matches | No payment used twice or overspent, no invoice overpaid | Part payments, overpayments and anything that needs a person |
| Trace a report or letter | Where every amount comes from | The claims, the quotes, the approver, the tone, the reader |
| Check a finished step before you commit | Missing files, empty notes, log rows with no result, reports changed by hand | The evidence for each Check it and checklist item |
| Check a step's files or an AI Worker's run | Which files are there and which are missing | What the run did against its rules and its authority |

## If something goes wrong

- **Claude doesn't use the skill.** Say its name: "Use the work-checker skill to…". Check it is switched on.
- **Claude works a number out itself.** Stop it and ask for the number from the code. The skill tells Claude never to do arithmetic in its head; a number with no code report behind it doesn't count.
- **Claude says it can't read your files.** Attach the files the check needs to the chat, and ask again. The review says how the files reached the code.
- **The code says it can't find a column.** It lists the file's columns. Ask Claude to inspect the file and use the right one.
