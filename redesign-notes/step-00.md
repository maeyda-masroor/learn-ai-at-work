# Step 00: Get Set Up and Check You're Ready

Branch: `bootcamp-redesign`. Status: **final** (14 December 2026), ready for Muhammad to commit on `bootcamp-redesign`.

Rule we kept: **every competency and every check stays.** What changed is how each check is done: Claude shows its evidence, and the learner checks it with the right tool.

| Section | Competency | Checked before | Decision | Checked now | Min before → after |
| --- | --- | --- | --- | --- | --- |
| How it works | (orientation) | Four parts, remediation table | Keep + add box | A new 🔎 box on how checking works: evidence, edge cases, check each fact once, checks become rules | 5 → 5 |
| A1–A6 setup | Accounts, apps, fork, clone | Click-by-click, in class | Move to pre-work | Same instructions, done at home before class, under "Before class: your pre-work checklist" with 4 tick boxes. Stuck learners bring it to class. Student guide class 1 updated to match | 60 in class → 0 in class (60 at home) |
| A7 project + instructions | Set up the project | Click-by-click | Keep | Unchanged | 20 → 20 |
| A7 "What can Claude do?" | Instruction vs permission vs verification | Claude self-reports, then a hand audit of GitHub apps and a NOTES write-up | Shrink | Claude self-reports, and the learner checks one claim (the linked folder) against Project settings. The GitHub audit is gone because nothing is connected until step 7. The answer goes into NOTES in Part C | 25 → 8 |
| Check 1: limit above 10,000 | Judge an AI answer | Open the file and compare | Keep, sharpen | Sort by limit and check Claude's list, looking hardest at the edge (exactly 10,000). The prompt doesn't give the trap away | 10 → 8 |
| Check 2: zip | Move files in and out | Zip + unzip to desktop | Shrink | Zip only, open it to confirm, delete it | 10 → 5 |
| Check 3: GitHub Desktop | Read, commit, tag, push | Done in Part C | Keep | Unchanged | 0 → 0 |
| Check 4: Markdown | Read headings, lists, tables | Separate quiz on the policy | Merge | Done inside check 7 step 2: verify the Policy thread's list against the file, answering the same three questions. Anchor and number kept | 10 → 0 |
| Check 5: spreadsheet | Filter and total | Filter and sum by hand | Reshape | Claude answers (disputed invoice, C001 open total, invoice list), and the learner verifies with filter + SUM. The checked total goes in NOTES for Step 01 to reuse | 15 → 10 |
| Check 6: data safety | Which data may go in | 3 scenarios | Keep + rule | Same scenarios. Answers 1 and 3 become two lines in the project instructions | 10 → 12 |
| Check 7: coordinator | Brief, threads, steer, approval stop | 4 tasks, 5 pass bullets | Keep, trim | Same tasks plus the Markdown check. Pass list cut to 3 | 30 → 28 |
| C1 brief | (repeat of A7) | Claude describes the project | Cut | A7's capability check covers it | 5 → 0 |
| C1 (was C2) NOTES | Record results | Claude makes a 7-row table | Keep, extend | The same prompt also records the route, the C001 total, the A7 answer and the reflection | 10 → 8 |
| C2 (was C3) commit, tag, push | Verify before keeping | GitHub Desktop | Keep | Unchanged, now framed as verifying what Claude wrote | 10 → 10 |
| C3 (was C4) Copperleaf README + 14-question quiz | Know the client | Read the README, then quiz (~50 min, not counted) | Move | Step 03 instruction 2 already does the same read and quiz, so it's done once, there | 50 → 0 |
| Reflection | Self-directed learner | 3 written lines | Keep the 3 questions, change how | Claude asks the same three questions in chat, one at a time, and records the answers in the learner's words. We tried merging them into one question, and Muhammad rejected it: the three are honest and good, and merging them made it harder. The friction was the writing, not the questions | 10 → 5 |
| Finding things in the apps | Reference | — | Keep | Unchanged | 0 → 0 |

**Total:** about 4h15 before → about 2h55 after. Of that, about 1 hour is pre-work at home (A1–A6), so **class time is about 1h55** (A7 project 20, capability check 8, checks about 70, Part C about 20).

**A6 (file creation):** Anthropic's help page (checked 14 Dec 2026) says it is on by default on Free to Ultra, and only Team/Enterprise owners can turn it off. So it came off the pre-work checklist (now 3 items) and became a one-line fix.

**Plain-English pass (Part A only, approved):** added one-line analogies (A1–A7, coordinator, thread, project instructions). Trimmed the intro, the 🆕 box, the 🔒 box, the capability check, A5, A6, A8 and A9. Cut the repeated "A project keeps one piece of work together…" paragraph and the skills pointer in A6 (Finding things in the apps covers both). Part A went from about 2,000 to 1,400 words. Muhammad then asked for one final pass over the whole README: Parts B and C, Finding things and the checklist got the same treatment (shorter tests, a commit/tag/push analogy in check 3, "approval stop" named in check 7, the thread reference turned into short bullets). The whole README went from about 7,270 to 5,840 words. Every check, answer, link and anchor stays.

**Neutral wording (Muhammad):** the class/home/self-learner framing came out of the step. Part A is now "First: accounts and apps" (A1–A6) and "Then: your Claude project" (A7–A9). The Student Guide keeps the class plan (A1–A6 before class) and links the new anchor.

## Knock-on changes to make elsewhere
- **Step 01:** reuse the learner's checked C001 total from Step 00's NOTES instead of counting it again (instructions 7 and 11).
- **Done:** AGENTS.md's Reflection rule and docs/take-charge-of-your-own-learning.md's "After each step: reflect" keep the three questions, which Claude now asks in chat and records. AGENTS.md's Step 00 description now names the pre-work split. docs/student-guide.md class 1 now has pre-work at home and the checks in class.
- **Step checklists:** they still say "three lines in your own words", which stays true. Each step's thread can add "recorded by Claude as you answered".
- **Other programs:** take-charge-of-your-own-learning.md is meant to be the same in all four programs. Mirror the "Claude asks and records" change there when the redesign is accepted.
- **Step 03:** now the only place the Copperleaf README and case quiz are done. Check its time estimate includes them.
- **README / student guide:** Step 00 time estimates, if they're quoted.

## Final state
- **Opening:** a 1-line summary, Copperleaf's ask and a 3-line "How it works". The 🔎 checking box moved to the top of Part B, and the check → book → time table is cut.
- **Part A:** "First: accounts and apps" (A1–A6, a 3-item checklist, A6 is a one-line fix) and "Then: your Claude project" (A7–A9). Each new thing has a one-line analogy.
- **Part B:** all seven checks stay, with light manual verification (sort, filter, read the source). We considered a second AI check and rejected it (pattern 15).
- **Part C:** one prompt records the results and the three reflection answers, and C2 (GitHub Desktop) is where the learner checks what Claude wrote.
- **Neutral wording:** no class, home or self-learner framing. Class timing lives in the Student Guide.
- **Length:** about 7,270 → 5,560 words. Time: about 4h15 → about 2h50.
- **Files changed:** step-00-readiness-check/README.md, AGENTS.md, docs/student-guide.md, docs/take-charge-of-your-own-learning.md, redesign-notes/.
- **Open for the authors:** the setup-map diagram's alt text and picture say the project is "on your folder and fork" (it is only on the folder), so the diagram needs redrawing.
