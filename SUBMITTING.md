# Submitting Your Work

> 🚧 **Under development.** The rubric and the steps below are planned and will be refined as the bootcamp is tested with learners.

This bootcamp is also an assignment. You do all your work in your own fork, commit each finished step, and tag and submit your work through the form **six times: once at the end of each milestone**, not after every step.

> ⛔ **Do not open pull requests to this repository.** Your work stays in your fork.

## 1. Fork the repository

[Step 00](step-00-readiness-check/README.md#part-a-set-up) walks you through sections 1 and 2 click by click. In short: on [panaversity/learn-ai-at-work](https://github.com/panaversity/learn-ai-at-work), click **Fork**, keep your own account as the owner and the name `learn-ai-at-work`, and click **Create fork**.

## 2. Clone your fork

In GitHub Desktop, choose **File → Clone Repository**, pick `<your-username>/learn-ai-at-work`, and click **Clone**. When asked how you plan to use the fork, choose **For my own purposes**. Then set up your Claude project as the README's [How we work](README.md#how-we-work-local-first-human-in-the-loop) describes.

## 3. Keep your fork in sync

Before each step, click **Sync fork → Update branch** on your fork's GitHub page, then **Fetch origin** and **Pull origin** in GitHub Desktop. Don't edit the bootcamp's own files (`README.md`, `AGENTS.md`, `SUBMITTING.md`, each step's `README.md`, or `copperleaf/`), so syncing never conflicts.

## 4. Do the work in each step folder

Save everything you make for a step in its `work/` folder, and write `NOTES.md` in the step folder: what you made, the choices you made, what you checked and how, and how ChatGPT's run compared with Claude's. Deliverables made in the apps (sheets, documents, slides) are exported into `work/` as files.

## 5. Keep real data out

Your fork is public. Use only Copperleaf's fictional files, or made-up (synthetic) material from your own field that you write from scratch ([10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)). Real material with the names changed isn't safe: amounts, dates and other details can still identify people and companies. Never commit passwords, account exports or real customer data. If you commit something real by mistake, tell your instructor and remove it; deleting the commit alone isn't enough, because the history stays public.

## 6. Commit as you go, and tag each milestone

**Commit and push** at the end of each class or work session, and wherever a step asks for a commit before a run (a plan, a review contract, a job's checks). One commit can hold every step you worked on: name them in its summary. Your commit history, with its dates, is how a grader sees the order of your work.

**Tag only each milestone.** When a milestone's last step is committed, in **History** right-click that commit, choose **Create Tag…**, name it `milestone-N-done` (for example `milestone-1-done`), and click **Push origin**. Steps don't get tags of their own.

**Need to resubmit?** Never move or delete a tag you have already submitted, because the grader may already have read it. Fix the work, commit it, tag the new commit `milestone-N-done-v2` (then `-v3`, and so on), push, and submit the milestone again with the new tag.

## 7. ChatGPT is optional

We recommend doing all the work in Claude. Every step ends with an optional part that repeats the job in ChatGPT; if you do it, save ChatGPT's result in `work/` too. It earns no extra points, and skipping it costs none. Where a step asks for a second opinion, you may get it from ChatGPT or from a fresh Claude chat that has never seen the work. The capstone is the one exception: its portability criterion needs either a ChatGPT run or a transfer plan in `NOTES.md` (the inputs, instructions, permissions and checks ChatGPT would need, marked *planned, not tested*).

### The core path

Instructions marked ➕ in a step are extensions. On the [core path](README.md#the-core-path-and-the-full-route) you may skip them, read the step's must-read lesson (named in its ⭐ note) and the sections behind your Check yourself misses rather than every lesson, and answer every practice question, as on the full route: checklist items that belong only to a ➕ instruction don't apply, and skipping them costs no points. Each step's Finish records your route at the top of its `NOTES.md` ([the notes layout](docs/notes-template.md)). Every other instruction, check and defence is required on both routes.

The [semester edition](docs/semester-edition.md) is a timetable for the core path and passes the same way: the steps and their checklists are the same as on every route. Each step's Finish records the route (`Semester edition`, or `Semester edition, on my own` if you study without a class) and your hours in class and at home. It is graded the same way in a class or on your own.

## 8. Submit each milestone

**📝 Submission form: `TODO: FORM LINK (the bootcamp team will add it here)`**

You submit six times, once each milestone's last step is committed and pushed and the milestone is tagged:

| Milestone | Steps | Tag | Defence |
| --- | --- | --- | --- |
| 1. Foundations, then whole jobs | 1 to 9 | `milestone-1-done` | Step 9 |
| 2. The big picture and judgment | 10 to 12 | `milestone-2-done` | None |
| 3. Describe an AI Worker | 13 to 16 | `milestone-3-done` | Step 16 |
| 4. Set it up before it starts | 17 to 20 | `milestone-4-done` | Step 20 |
| 5. Run, govern and fix | 21 to 23 | `milestone-5-done` | Step 23 |
| 6. Prove it | 24 to 27 | `milestone-6-done` | Step 24, then the changed-data check |

For each milestone, the form asks for:

| Field | Example |
| --- | --- |
| Your fork's URL | `https://github.com/<your-username>/learn-ai-at-work` |
| Milestone | `3` |
| Milestone tag | `milestone-3-done` (or its `-v2` if you resubmit) |
| Screenshot: Claude | One of the milestone's jobs running or finished in Claude. Your work files and check logs show the rest |
| Defence video | A link to the milestone's recorded project defence, if it has one |

Every step in the milestone must be committed and pushed before you tag and submit it. A missing step means the milestone is returned unmarked, so check each step's `NOTES.md` and `work/` on your fork's GitHub page first.

### Before you share a screenshot or recording

Your screenshots and recordings are public evidence, so check every one before you share it. This is compulsory:

- [ ] **Notifications off.** Turn on Do Not Disturb or Focus, so no message pops up while you record.
- [ ] **Nothing else open.** Close other tabs, windows and apps; record one window if you can.
- [ ] **No account details.** No email addresses, phone numbers or account menus, and no sidebar showing the titles of your other chats.
- [ ] **No secrets.** No passwords, API keys or tokens, and no settings page that shows them.
- [ ] **No unrelated files.** No desktop, downloads folder or file list showing your own files.
- [ ] **No private messages.** No inbox, chat or message history from your other work or life.
- [ ] **Only made-up data.** Copperleaf's files, or material you made up yourself.
- [ ] **Watched back.** Look through it before you share, and crop or record again if anything slipped in.

## 9. How your work is graded

Each milestone is graded once, out of 10, and passes at 7: six grades for the whole bootcamp. The grader reviews your fork at the milestone tag you submitted, on the criteria below, judged across every step in the milestone. They read every step's `NOTES.md`, `work/` folder and check log, and check two steps in depth: the step with the defence (step 12 in milestone 2) and one more step of their choosing. So every step still has to be done well; you just don't wait for a grade after each one. Your step checklists are how you check your own work before you submit.

| Criterion | Points | What the grader checks, in each step of the milestone |
| --- | --- | --- |
| Done in Claude | 3 | The step's job was done in Claude, as the deliverables, the check logs and the milestone's screenshot show. A feature the step asks you to run live (a project, scheduled or triggered task, connector, skill or cloud session) that you could only run by hand, clearly labelled **simulated**, earns 2. That is the only point a milestone can lose for route limits |
| Makes what the step asks | 2 | Everything in the step's **What you will make** and **Submission checklist** is in `work/` |
| Fit for its reader | 1 | Clear, in the right form, and something Copperleaf's manager could use as it is |
| Checked and governed | 2 | Numbers and claims traced to their sources, the checks done before the work was kept (from step 18, written before the run), no real data, and the worker kept inside its limits |
| Check yourself | 1 | The book's Check yourself round for the step, done without AI help, with your score in each exam domain in `NOTES.md` and what you will re-read for any domain under 70 percent. Steps 10, 25, 26 and 27 have no round of their own: in step 10 this point is for the exam route in your `NOTES.md`, in step 25 for both sample exams sat and recorded by domain, in step 26 for the Check yourself rounds you redid, and in step 27 for your timed sittings and the readiness-gate decision On the [fast track](README.md#fast-track-for-experienced-professionals), a first round done before the reading counts if it is 80 percent or better in every domain. |
| NOTES.md | 1 | A short explanation, in your own words, of what you made, what you checked and what you changed, and your route and hours in class, at home and in total, plus the three [reflection](docs/take-charge-of-your-own-learning.md#after-each-step-reflect) lines: what you learned, what was hard and how you got past it, and what you will learn next on your own |

**Project defence (steps 9, 16, 20, 23 and 24):** pass or fail. A milestone that has one doesn't pass without it.

**Automatic fail for the milestone:** real personal or company data in your fork or the apps, an invented figure or citation presented as checked, a simulated run or a transfer plan presented as a live one, an action the step said only a person may take (such as sending a message outside Copperleaf), or work copied from another learner.

**Milestone 6 (steps 24 to 27).** The capstone is graded on its own rubric, and steps 25 to 27 on the criteria above; the milestone passes when both do, and after the changed-data check. Finishing the bootcamp and being ready for the exam are separate: step 27 passes on honest, checked sittings, both mocks and a booking decision, **whether or not you have met the readiness gate yet**. If you haven't, your note for Amira says what you will revise, and you keep sitting after the bootcamp, before you book. **Capstone (step 24):** graded on the book's [Part II capstone rubric](https://agentfactory.panaversity.org/managing-ai-workers/overview/#the-part-capstone): six criteria, each Not yet (1), Meets (2) or Exceeds (3); to pass you need at least Meets on every criterion and 14 of 18 points. A review contract written after the run fails the capstone. It also needs its project defence. (The book's sample exams are now in steps 25 to 27.) The capstone is complete only when `NOTES.md` also has the required-reading paragraph: after reading [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/) and the three pages after it, which service you would sell first, to whom, and at what price per result. It earns no points, but a capstone without it is returned as incomplete. For portability, a transfer plan can reach Meets but not Exceeds: Exceeds needs a real run in ChatGPT as well as Claude.

**The changed-data check (compulsory, once, before you graduate).** Your graders keep a changed copy of Copperleaf's files that you have never seen: some amounts, payments and credit limits are different. After you submit milestone 6, they send it to you, and within 48 hours you rerun your job on it with the same brief, envelope and review contract, and check the result. Do it in one of two ways: live, on a call with a grader watching, or in one continuous, uncut screen recording (up to ten minutes) that starts with you opening the file they sent. If your capstone used your own role, run your step 20 Copperleaf worker on it instead. It is pass or fail, and you don't graduate without a pass: if you understand the work, the same setup gives the right answer on new data.

## 10. Defend your work

Claude does much of the work, so the bootcamp checks that you understand and own it. At the end of each milestone (steps 9, 16, 20, 23 and 24) you record a **project defence**: a screen recording, with your voice, of you walking through your own work. It is the conversation a manager, a client or an interviewer will have with you.

**Length:** up to five minutes (up to ten for the capstone). **Where:** any link the grader can open without signing in.

**How to record:** your computer can already do it, with your voice. On a Mac, press Shift-Command-5 and choose to record the screen, with your microphone turned on under **Options** ([Take a screenshot or screen recording on Mac](https://support.apple.com/guide/mac-help/take-a-screenshot-or-screen-recording-mh26782/mac), Apple). On Windows, open the Snipping Tool and choose **Record** ([Use Snipping Tool](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), Microsoft). Upload the video to any service that gives you a link, such as Google Drive or YouTube (set to *unlisted*), and check the link works in a private browser window before you submit it.

Cover these things, in your own words:

1. **It works.** Show the job running or finished in Claude or ChatGPT, in under a minute.
2. **One claim, end to end.** Pick one number or policy statement in your deliverable and trace it to its source: the input file, the KSoR concept, or a calculation you redo on screen.
3. **One governance decision.** One thing the worker may not do, or one piece of data that stays out, and how you made sure of it.
4. **One change you made.** Something the AI produced that you changed, refused or fixed, and why.
5. **From step 21 on, one prompt you wrote yourself.** Show it, and say what it asks for and why.

Talk, don't read: a script written by an AI and read aloud doesn't count as a defence. Before you share the link, go through the [privacy checklist](#before-you-share-a-screenshot-or-recording).

## Getting help

- Re-read the step's README and the book lessons it links, and ask Claude in your Claude project's main chat to explain what is unclear.
- Ask your instructor or classmates through the bootcamp's usual help channel. Don't use pull requests for questions.
