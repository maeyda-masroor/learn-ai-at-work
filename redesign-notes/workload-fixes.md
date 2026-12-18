# Workload fixes after the ChatGPT review (15 December 2026)

ChatGPT's review of the merged branch gave 7/10 for the curriculum and 5/10 for solving the workload problem. Three of its five fixes were made:

1. **Grading per milestone, not per step.** Learners still commit and tag every step, but submit six times (at steps 9, 12, 16, 20, 23 and 27) and get six grades, each out of 10 on the same six criteria judged across the milestone's steps. The grader reads every step and checks the defence step and one more in depth. SUBMITTING sections 8 and 9, the Keep it of each milestone's last step, the README, the Student Guide and its grading diagram changed.
2. **A workspace for each class** in `docs/classes/`: the job, the files, what you'll make, a time plan for the 3 hours, today's instructions and prompts copied from the steps, a "Done today when" checklist and the home work. Linked from every step's 🎓 note. It is the page learners start from; the steps are the reference.
3. **The capstone built in pieces.** Capstone checkpoints at the end of steps 20, 22 and 23 (choose the job; list the gaps; bring the documents forward and fix the gaps), all in `step-24-capstone/work/capstone-plan.md`. Step 24's instructions 1 and 2 are skipped when they were done, so class 13 holds the review contract, the run and the review. The review contract is still committed in step 24, before the run.

Not made at first: an automated verification assistant. It was added after the second review (see below). The pilot it asked for is still owed.

## Second review (7.5/10, workload 6/10)

- **Fixed two order bugs in the timetable.** Step 05 needs the fourth rule and step 07 copies the sixth, but both rules were made in a Finish done at home. Each rule is now its own instruction, 7a, before the Finish, done in class 3 and class 4.
- **Lighter Git.** Commit and push at the end of each class or work session (one commit can hold several steps), plus the commits a step asks for before a run. Only milestones are tagged (`milestone-1-done` to `milestone-6-done`). The how-we-work diagram was redrawn.
- **Finishing the bootcamp and exam readiness are separate.** Step 27 passes without meeting the readiness gate (SUBMITTING, step 27 ⏱️ note).
- **Kept as they are:** all 347 practice questions (the maintainer's rule).

## The work-checker skill (a prepared verification tool)

The maintainer chose to give learners a prepared tool rather than have them build one, then asked for it as an Agent Skill with both AI and code, installed from a zip in the Claude Desktop chat tab. `skills/work-checker-skill.zip` (source in `skills/work-checker/`) is uploaded in Step 00 (A7a: Plugins → Add → Upload plugin; or Customize → Skills → Upload a skill) and tested with its `selftest` (12 planted mistakes). Learner guide: `docs/work-checker.md`.

- **Code half:** `scripts/check.py`, Python standard library, no AI: `inspect`, `selftest`, `total`, `compare`, `ages`, `allocations`, `figures`, `files`. Reports are saved unedited and end with each file's size, line count and fingerprint.
- **AI half:** Claude explains each exception, then reviews what code can't (rules and their edges, holds, approvers, claims and sources, quotes, dates, the reader, a Worker's run against its rules), writing leads with quotes into a `-review.md` beside each report. It never does arithmetic, never fixes the work, never gives a verdict, and reads the rules from the learner's files only.
- **Where:** the maintainer chose to use it from step 03: control totals and allocations in step 03, figures by band and every age in step 04 (the hand sums and the one age by hand are gone). Step 05 tests it by planting two mistakes in a copy of the list. It is used in steps 03 to 07, 09, 11, 12, 13, 15, 17, 18 and 21 to 24 (06, 12, 22 and 23 added later at the maintainer's request); the capstone keeps two numbers by hand.
- **Risk:** the review's leads can point at a policy trap. Graders credit a trap only when the learner's log shows the quote found and the decision made (grader key).
- Tested on step 05's figures (total 36,878.25; overdue 17,765.64) and on planted errors. Not yet tried by a learner in the chat tab.
- **Home work checks** (maintainer's request): learners check home work in the chat tab right after doing it. `quiz` scores a step's practice questions (all 347 parse); `stepcheck` plus Claude's evidence review before every commit (`work/step-check.md`, prompted in every step's Keep it and every class workspace). Reports carry a seal so `stepcheck` can tell one was edited. Self-test: 16 cases.
- **Practice questions skill** (maintainer's request): separate interactive skill `skills/practice-questions` (show one question word for word, wait, verdict from the key by code, explain why right / why the learner's choice is wrong, score by domain; mocks reviewed only after a full timed sitting). Installed with the work-checker in Step 00 A7a; linked from every step's practice note and every class home line. Scoring removed from the work-checker.
- **Mock mode** (maintainer's request): the practice-questions skill runs Mock A/B as a timed 120-minute sitting (mock-begin/answer/status/finish, answers in work/mock*/my-answers.md with start and finish times), no help until the end, then score, explanations of missed questions and the learner's questions. Step 27 allows this or paper; the book's sample exam stays AI-free.
- **Generated sets** (maintainer's request): the practice-questions skill writes extra step questions (work/extra/set-N) and new mocks (step-27/work/mock-c on) with key written first, checked by `validate` before use; labelled Claude-written; never replace Mock A/B. Found: Mock A's right answer is the longest option in 20 of 56 single-answer questions (36%), Mock B 17 of 52 (33%), above the repo's 'about a quarter' rule.
- **Option lengths rebalanced** (maintainer's request): the right answer was the longest option in 36% of Mock A, 33% of Mock B and up to 45% of some steps, and the shortest in up to 60% of others. 42 options in 22 steps and both mocks were lengthened or trimmed by a few words, with no change of meaning and no key changed. Now the right answer is the longest in 16% of step questions (no step above 25%), 19% of Mock A and 21% of Mock B, and the shortest in 20% of step questions (no step above a third). All 487 questions still parse.

## ChatGPT review at 8.7: checker fixes

- `stepcheck` and `files` read "All in this step's `work/` folder": each listed file is found in the step folder or its `work/` folder, a bare file beside folders on one line (step 27's `my-answers.md`, `review.md`) is looked for inside each folder, and an alternative in brackets ("and `runs/chatgpt/`, if you also run it in ChatGPT") is no longer required.
- Check yourself scores are asked for only when the step's Learn first links a chapter's Check yourself round (not steps 00, 10, 24 to 27). Class 13 home work item 2 and step 10's class note no longer ask for a round; the notes template names steps 10, 24 and 25 to 27.
- Two new self-tests (18 in all).
