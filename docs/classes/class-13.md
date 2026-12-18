# Class 13: The capstone

**Steps:** [Step 24](../../step-24-capstone/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** Copperleaf is ready to let the Receivables Worker take the weekly run for real. Before Amira signs off, she wants one complete job she can audit from brief to result.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Every prompt you need today is below, copied from the steps; the step READMEs stay the reference for reading, home work and anything this page doesn't cover.

**Before class: read in the book** (at home, so class time goes on the job). Read the must-read lesson for each step; it is what today's work uses. Leave each chapter's *Check yourself* round until after class.

- **Step 24:** [Part II: the part capstone](https://agentfactory.panaversity.org/managing-ai-workers/overview/#the-part-capstone), the one lesson to read first. If you have time, also: [Appendix C. Preparing for PCAO-F and CCAO-F](https://agentfactory.panaversity.org/appendices/exams/associate-foundations/overview/), [Certification and Portfolio Roadmaps](https://agentfactory.panaversity.org/certification-and-portfolio-roadmaps/), [From Skills to Income](https://agentfactory.panaversity.org/from-skills-to-income/overview/).

**Also before class.** Capstone checkpoints 1 to 3 (after classes 10, 11 and 12), so step 24's instructions 1 and 2 are done.

**Have open.** Your Claude project (or the `Copperleaf Receivables Worker` project), a spreadsheet app, GitHub Desktop.

**What you'll make** (some of it is finished at home):

*Step 24: Capstone: A Delegated Job You Can Prove*

- `capstone-plan.md`: your job, its four documents and the gaps you fixed, from the three capstone checkpoints
- `brief.md`: the Four-Part Brief for the job
- `ksor/`: the five approved concepts the worker answers from
- `authority-envelope.md`: what the worker may do on this job
- `review-contract.md`: committed **before** the run
- `runs/claude/`: the run, with its record (and `runs/chatgpt/`, if you also run it in ChatGPT)
- `review.md`: the review against the contract, every claim traced, with verdicts
- `audit-pack.md`: one page for Amira that walks from the brief to the signed result, linking every file
- `self-assessment.md`: your own score on the six criteria, with evidence for each
- A recorded project defence of up to ten minutes
- `work/my-checks.md`: your log of every check, with your results in your own words
- `work/checker/`: the checker's reports, unedited, with Claude's review beside them

## The plan for the 3 hours

| Start | Do | Where | Done when |
| --- | --- | --- | --- |
| 0:00 | Concept talk: the order of work, and the audit pack | — | — |
| 0:15 | Write the review contract; commit the four documents before the run | Step 24, instruction 3 | The commit is in History |
| 0:40 | Run it in Claude, approving each stop after checking it | Step 24, instruction 4 | `runs/claude/record.md` |
| 1:30 | Review against the contract: recompute, trace, match, compare | Step 24, instruction 5 | Every claim traced, every verdict yours |
| 2:50 | Commit | Keep it | Pushed |

## Today, step by step

### Step 24: Capstone: A Delegated Job You Can Prove

Today: instructions 3, 4, 5, in this order. The [step itself](../../step-24-capstone/README.md) has the reading, the full **Check it** list and everything for home.

> 🛠️ **Work with the [Panaversity AI Method](../../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold nine rules, so your prompts don't need to repeat them. A run in another project, or in ChatGPT, doesn't have them, so a run prompt there must say what matters (draft only, send nothing). Log every check as you go: type `Log:` in your Step 24 thread and say what you did; Claude adds the row and asks you for the result. The log is part of your evidence.

**3. Write the review contract, and commit it first.** Update `work/review-contract.md` for this job: what must be checked, what evidence comes back, what counts as success, and what stops the worker. Then, in GitHub Desktop, commit **the brief, the KSoR, the envelope and the review contract on their own**, with the summary `step-24: brief, KSoR, envelope and review contract, before the run`, and push. This commit is the proof the capstone's sixth criterion asks for.

**4. Run it in Claude.** In your `Copperleaf Receivables Worker` project from step 20 (refreshed with this step's concepts), or in a fresh thread of your bootcamp project (ask for one in its main chat), write the run prompt yourself. It must: point to `work/brief.md` as the job and say the as-of date; keep the worker inside `work/authority-envelope.md`; allow rule answers only from `work/ksor/`; stop where the brief says; save the results in `work/runs/claude/` with a `record.md` listing every file read (with its date) and every step; and say draft only, send nothing.

Approve each stop only after checking that stage.

**5. Review against the contract.** In `work/review.md`, read the record first, then run the four checks in order (recompute, trace, match, compare), trace every claim to its file or concept, and give each output a verdict. This is the capstone, and the changed-data check gives you files you haven't seen, so nothing is reused here: recompute every number a decision depends on from the source files with the [work-checker skill](../../docs/work-checker.md) (`allocations`, `total` and `ages` on the source files and the run's outputs, `figures` on each deliverable), saved in `work/checker/`, and look into every exception. Then work out two of those numbers yourself with a spreadsheet sum or filter, the two your decisions turn on most, so you can show the checker and your own sum agree. For the trace, you may ask Claude to quote each claim's line and then find each quote with Ctrl+F (Cmd+F on a Mac). Every verdict is yours. `Log:` each check.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] The commit is in History
- [ ] `runs/claude/record.md`
- [ ] Every claim traced, every verdict yours
- [ ] The brief, KSoR, envelope and review contract are committed before anything in `work/runs/`.
- [ ] Every number a decision depends on is recomputed by you from the source files.
- [ ] Every claim traced to a file or a concept.
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** First ask the work-checker skill to check each step you worked on (`Use the work-checker skill to check my step NN before I commit.`); anything it lists that you finish at home is fine. Then review **Changes** in GitHub Desktop, make one commit for today's work, naming the steps in its summary, and push. Work you finish at home is committed when it is done.

## Home work after class 13

Do it in the **chat tab** of Claude Desktop, in your project, with the two skills you installed in Step 00. Each prompt below is exact: copy it as it is.

**1. Finish the work.** Instructions 6 to 8 (audit pack, self-score, finish), the portability section and **defence 5**. Then steps 25 to 27 at home (and in the optional mock classes).

**2. No Check yourself round this time.** Step 24 is the capstone, so it has no chapter round of its own and its `NOTES.md` needs no scores. Your defence and self-score take its place.

**3. Practice questions.** Each is shown one at a time; answer first, then Claude tells you if you were right, explains why, and answers your questions.

```text
Practice questions for class 13.
```

Want more? The book's own lesson quizzes for the same steps:

```text
Use the practice-questions skill for the book's questions for step 24.
```

**4. Your notes and reflection.** Fill in each step's `NOTES.md` (layout in [the notes template](../notes-template.md)), ending with your reflection: what you learned, what was hard and how you got past it, and what you will learn next on your own.

**5. Check each step before you commit it.** Run this for the step, fix what it lists, then commit and push in GitHub Desktop:

```text
Use the work-checker skill to check my step 24 before I commit.
```

**6. Then the exam steps,** at home: [step 25](../../step-25-know-the-exam/README.md), [step 26](../../step-26-revise-weak-domains/README.md) and [step 27](../../step-27-timed-practice/README.md), with the same prompts for their practice questions and checks (`Practice questions for step 25.`). Mock A and Mock B run in the same skill: `Use the practice-questions skill to run Mock A.`

**7. Submit milestone 6,** last, after step 27 is done: tag the last commit `milestone-6-done` in GitHub Desktop (**History**, right-click, **Create Tag…**), push, then submit it through the form ([SUBMITTING.md, section 8](../../SUBMITTING.md#8-submit-each-milestone)).
