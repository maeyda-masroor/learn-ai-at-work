# Step 02: Markdown: One Page, Checked

Branch: `bootcamp-redesign`. Status: **edited** (15 December 2026). Muhammad approved the whole proposal ("go ahead for 02"). Waiting for his review, then he commits on `bootcamp-redesign`.

Rule we keep: **every competency and every check stays.** Only how each check is done changes. The 10 practice questions are untouched. Steps 03 and 04 are being redesigned in parallel, so shared files (README, AGENTS.md, skills map, student guide, patterns.md) are not edited here: their changes are listed at the end.

## 1. Already covered: skip or point back

| What Step 02 does now | Already covered in | Proposal |
| --- | --- | --- |
| "Why this step matters" ¶1: AI writes Markdown, marks like `#`, `-`, `|` | README glossary ("Markdown"); Step 00 check 4 (read the policy's marks in a text editor, `##` = second-level heading) | One line pointing back. Keep only what is new: the same reply looks different in each place you paste it |
| "A neat page is only as right as its lines", sure style | README first 15 minutes (idea 1), Step 00 🔎 box, Step 01 | Cut to half a line |
| Appendix A trap explained ("lists the old rules") | Step 01 instruction 3 and its answer block ("90 days is the old rule in Appendix A"), and Step 01's question "is it the rule in force?" | Don't explain it again, and don't give it away in the prompt. The prompt says "use only rules in force today", as a professional would |
| Instruction 1: sync your fork and open the project | Step 01 has no such instruction; Step 00 set up the project | Cut as an instruction. One line above the instructions: work in your project's main chat |
| Instruction 2: look at the marks in a plain text editor | Step 00 check 4 did this for the policy | Keep only the new part: the **AI's** reply pasted into two places (plain editor and an email) |
| Instruction 6's second half: open the summary in a text editor, is every heading `#`? | Instruction 2 and Step 00 check 4 | Cut |
| Instruction 7: "new chat" | Step 01 instruction 5 taught that a new chat forgets | Point back in one line. Instruction 7's real point stays: **does the page work alone** as the AI's only source? |
| Section 4.1 (hold rule, both halves) | Checked in Step 01 instruction 3 | Reuse: the row is marked "checked in Step 01", only the wording is compared |
| Reminder days 7, 21, 35, 45, 60 | Step 00 check 4 counted the table's 5 rows | Reuse: compare the numbers, no new lookup |
| List of the policy's sections | Step 00 check 7 (Policy thread, checked against the file) | Reuse for the "did the page leave a section out?" check |
| "Name the section and quote the exact line" | Step 01's project rule | Prompts rely on it; the check table's quote column comes from it |
| Choose a model | Not in Step 02 (it is Step 03's instruction 4) | Nothing to cut here |

## 2. How each check gets easier

The time sink was instruction 5: 25 to 35 rows, each read against the policy by hand, up to an hour. The fix: **every row comes with section + exact quote, and the learner checks it with one of four quick moves.** Most rows are checked by one look at a table the policy already has. No second AI is used to check: two AIs agreeing is not proof.

| Rows | Quick move | Why it's enough |
| --- | --- | --- |
| The four topics Appendix A lists (payment terms, hold trigger, where limits come from, Finance Manager's credit-note limit) | One look at Appendix A's **Current rule** column, and the bullet's section is not Appendix A | The trap lives here; the policy itself states the current value |
| Who approves what (limits, holds, credit notes, write-offs, refunds, bank details, final notice) | One look at **section 11's table** | The policy's own approval table; catches the 1,000 vs 2,500 slip twice |
| Hold rule and reminder days | Already checked (Step 01 instr. 3, Step 00 check 4): mark "checked in Step 0X", compare the numbers | Check each fact once |
| Everything else (about 8 to 10 rows) | Ctrl/Cmd+F a few words of the quote: is it there, in the section named, and does the bullet say all of it? | Quote and find, ~20 seconds a row |
| Anything left out | Claude lists policy sections with no bullet; the learner glances at it against the section list checked in Step 00 | Catches omissions, which a row-by-row check can't |

The learner gives every row a verdict (the competency "every bullet checked by you" is unchanged) and types them in one line, `Verdicts: 1-9 yes; 10 drops "or 10 percent"…`; Claude writes them into the table in the learner's words (pattern 17). Fixes (instr. 4): Claude shows old and new line; the learner finds the new quote once.

**Optional ChatGPT:** compare ChatGPT's page with the checked Claude page (pattern 22). Claude lists only the lines that differ; the learner checks those against the policy. Agreement rests on the person's check of the Claude page, not on two AIs agreeing.

**Time for the check:** about 60 min → about 20 min.

## 3. Competencies: where practised, where the evidence is

| Competency (exam domain) | Practised in | Evidence |
| --- | --- | --- |
| Read and write Markdown; rendered vs raw (D1) | 1 | `NOTES.md` line on what the table looked like in each place (asked in 6) |
| Ask for the shape the next reader needs (Output adaptation) | 1 | Same NOTES line; skills map "2 (2 to 4)" becomes "2 (1)" |
| Write a checkable brief: one rule per bullet, source marks (D1) | 2 | `work/credit-policy-summary.md` |
| Check a copy line by line against its source (D2) | 3, 4 | `work/policy-check.md`, every row with the learner's verdict and how they know |
| Superseded rules; rule in force (D5) | 2, 3 | Appendix A rows in `policy-check.md` |
| Keep a page as a file and use it as an AI's only source (D5, D3) | 5 | `NOTES.md`: three answers, each compared with the checked rows |
| A useful check becomes a Worker rule | 6 | New line in project instructions; fresh-thread test result in `NOTES.md` |
| Self-directed learner | 6 | Check yourself scores, hours, three reflection answers in NOTES |

**Gap closed:** the old check had no test for **omissions** (a rule the page left out). The "sections with no bullet" line adds it.

## 4. Story arc

Rosa's ask: nobody reads the long policy; she wants one page, and proof. (1) See how a reply changes shape and keeps its facts. (2) Make the page. (3) Prove it, row by row, quickly. (4) Fix what was wrong. (5) Hand the page alone to a fresh AI and see it answer correctly, with section marks. (6) Teach the Worker: from now on every summary it writes carries source marks and only current rules. **Ending:** in a fresh thread, Ben asks for a three-line summary of who approves credit notes and write-offs, and the Worker, unprompted, writes 2,500 (not the old 1,000) with "(6.3)" and "(7.2)" after each line. Step 01's Worker quoted; Step 02's Worker writes pages you can check.

## 5. Instructions and prompts (7 → 6)

Above the instructions, one line: work in your project's main chat unless the instruction says otherwise.

**1. Same facts, two shapes** (old 2 + ➕3).
```text
I'm doing Step 02. Show the five largest payments in copperleaf/payments-week-44.csv as a Markdown table (payer, amount, reference). Then the same table in a code block. Then the same five as a plain list Ben could paste into an email.
```
Paste the table into a plain text editor and into an email. Same five payments, same amounts, in all three shapes?

**2. Turn the policy into one page** (old 4).
```text
Read copperleaf/policies/credit-and-collections-policy.md. Write step-02-markdown/work/credit-policy-summary.md, one page for the finance team and for AI tools: a title; one line with the version, effective date and owner; a ## heading per topic; one rule per bullet, ending with its section, such as (4.1). Keep every number and every "or" exactly as written. Use only the rules in force today. Never commit or push.
```

**3. Check every bullet** (old 5).
```text
Make step-02-markdown/work/policy-check.md: a table with one row per bullet (#, Bullet, Section, Exact quote, My verdict), leaving My verdict empty. Below it, list any numbered policy section that has no bullet.
```
Then the four quick moves (section 2 above), and: `Verdicts: …`, which Claude writes in.

**4. Fix what's wrong** (old 6, first half).
```text
Fix bullets [numbers] only, from the policy. Show each old and new line, with the new quote, and update policy-check.md.
```
Find each new quote once.

**5. Use the page alone** (old 7). In an incognito chat (a new chat forgets, as Step 01 showed), attach only the summary and ask:
```text
Using only the attached page, answer with the section mark: When is an account put on hold? Who can approve a credit note of 1,800? What are the payment terms?
```
Compare each answer with your checked rows, not the policy again. Log the three in NOTES (asked in 6).

**6. Answer Rosa, keep a rule, reflect** (new; replaces the alone-written NOTES lines). After Check yourself:
```text
Help me finish step-02-markdown/NOTES.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. What the table looked like in the text editor and in the email.
2. The three answers from the page-only chat, and whether each matched my checked rows.
3. My reply to Rosa: is the page ready, and what's the proof?
4. My Check yourself score in each domain, and what I'll re-read for any under 70 percent.
5. Hours this step took.
6. What I learned. 7. What was hard, and how I got past it. 8. What I'll learn next on my own.
Then suggest one line for our project instructions that makes this step's check automatic. Show it; don't add it.
```
Expected line: "When you summarise rules, end each line with its section, and use only rules in force." Learner adds it, then: `In a new thread that sees only this message: Give Ben a three-line summary of who can approve credit notes and write-offs.` Each line should carry its section and the current limits, without being asked.

Fast track: instructions 2, 3, 5 and 6 (was 1, 4, 5, 7). Core path: everything except the optional ChatGPT part (no ➕ left).

## 6. Section table

| Section | Competency | Check now | Proposed check | Decision | Min before → after |
| --- | --- | --- | --- | --- | --- |
| Opening (summary, ask, 4 notes) | Orientation | — | Summary 2 lines; time and fast-track lines updated | Trim (16) | 3 → 2 |
| Learn first | Reading | — | Same links | Keep | — |
| Why + What you will learn + Key concepts | Understand Markdown | Same ideas said 3 times | Why = 3 lines pointing back; Learn = 4 bullets; each concept gets a 5–7 word analogy (Markdown = typed notes on how text looks; rendered = the printed page, not the draft; source mark = a footnote pointing to the rule; superseded rule = an old rule kept on file) | Trim, add analogies (12, 13, 20) | 8 → 4 |
| 1 Sync and open | Setup | — | One line above the instructions | Cut | 5 → 0 |
| 2 + ➕3 See the marks; shape for the reader | Markdown; output adaptation | Look | One prompt, three shapes; compare in two places | Merge (5) | 20 → 10 |
| 4 One page | Checkable brief | — | Leaner prompt; trap not given away | Change how (3) | 10 → 10 |
| 5 Check each rule | Verify against source | 25–35 rows read by hand | Four quick moves; reuse Step 00/01 facts; omission list; verdicts in one line | Change how (2, 4, 17, 18, 23) | 45–60 → 20 |
| 6 Fix, see marks | Correct; Markdown | Ask fix; text editor look | Fix with old/new + quote; marks look cut | Change how, trim | 15 → 8 |
| 7 New chat | Page works alone | Check answers against the full policy | Incognito, page only; compare with checked rows | Change how (22), point back | 20 → 12 |
| New 6 Rosa, rule, reflect | Explain; Worker rule; self-directed | NOTES lines written alone | One prompt, one question at a time; rule; fresh-thread test | Change how (6, 8, 24, 25) | 20 → 15 |
| Optional ChatGPT | Second app | Full line-by-line check again | Diff against the checked Claude page; check only differences | Change how (22) | 45 → 25 |
| Check it (5 boxes + answer) | Verify before keeping | — | Boxes read from `policy-check.md` columns; add "the rule works" box | Keep, adjust | 15 → 5 |
| Practice questions | Exam | — | Untouched | Keep | — |
| Keep it, checklist, References | Commit, tag, push | — | Reflection item "recorded by Claude as you answered"; rule item added | Keep | 10 → 10 |

**Time:** the work goes from about 2½ hours to about 1½. Step estimate: full route **about 2 to 2½ hours** (was 3 to 4), core path **about 1 hour** (was 1 to 2). Milestone and bootcamp totals not changed.

## 7. Stale app facts

- "Copy the first table": in Claude, the **copy button** copies the Markdown text (marks and all), while **selecting** the rendered table copies a formatted table. The step should say which one to use for each paste. To confirm on a current Claude Desktop before editing.
- "Paste into a Word or Google document, you may see a table or a mess": Google Docs can now turn pasted Markdown into formatting (an option it offers). Replace with "an email", as the book's lab does.
- "TextEdit set to plain text, or Notepad": still right; keep.
- Instruction 1's "sync your fork, pull": gone with the instruction.

## 8. Shared files to change (not edited here; parallel threads)

- `README.md` line 369, fast track: "step 2, instructions 1, 4, 5 and 7" → "2, 3, 5 and 6".
- `docs/ccao-f-skills-map.md` line 22, Output Adaptation: "2 (2 to 4)" → "2 (1)".
- `docs/student-guide.md` lines 407–409: in class "step 2 instructions 1 to 5" → "1 to 3"; at home "step 2's fix and the new-chat test (instructions 6 and 7)" → "fix, page-alone test and rule (4 to 6)".
- `patterns.md`: new candidates after approval: "Check against the source's own summary tables" (Appendix A, section 11) and "Check omissions, not just lines".
- Hour totals: not changed (done together later).

## Final state (after "go ahead")

- **Instructions:** 6 (was 7), as in section 5. Prompts as proposed, lightly trimmed.
- **Copy-button fact:** written so it doesn't depend on unverified app behaviour: the code block's copy button goes into the plain text editor (marks show); the rendered table, selected on screen, goes into an email (a table shows).
- **Check (instr. 3):** four quick checks (Appendix A's right-hand column; section 11's table; "checked in Step 00/01"; Ctrl/Cmd+F the quote) plus the list of sections with no bullet. Verdicts typed in one line; Claude writes them in the learner's words.
- **Ending (instr. 6):** NOTES by one question at a time (payments table seen, page-only answers, reply to Rosa, scores, hours, three reflection questions); then the Worker's **second rule**: "When you summarise rules, end each line with its section, and use only the rules in force." Tested in a fresh thread: "From Copperleaf's credit policy, give Ben a three-line summary of who can approve credit notes and write-offs" (names the policy so the thread doesn't just copy the learner's summary file).
- **Check it:** 7 boxes (added "nothing needed is left out" and "the rule works"); answer block unchanged. Submission checklist adds the rule line; reflection "recorded by Claude as you answered".
- **Time in the step header:** full route 3–4 h → 2–2½ h; core 1–2 h → about 1 h. Milestone and bootcamp totals not touched.
- **Words before Practice questions:** 1,768 → about 2,360. The prompts now do the recording and ask for quotes, and the check has its four quick ways written out: reading went up, work went down (the hour-long column is about 20 minutes).
- **Practice questions:** byte-identical.
- **Files changed:** `step-02-markdown/README.md`, `redesign-notes/step-02.md`. Shared files not touched (parallel threads): see section 8 for the edits they need.

## New pattern candidates (now patterns 26–28 in patterns.md)

26. **Check against the source's own summary tables.** When the source already states the answer in one place (Appendix A's current-rule column, section 11's approval table), check a group of rows with one look instead of row by row. (Step 02, instruction 3)
27. **Check what's missing, not just what's there.** A row-by-row check can't see a dropped rule. Ask for the list of source sections with no line, and judge those. (Step 02, instruction 3)
28. **A rule test must name the source, not the learner's copy.** When the learner's own output sits in the folder, the fresh-thread prompt names the original source, so the result comes from the rule, not from copying the checked file. (Step 02, instruction 6)

## Step 01 learner-test fixes applied (15 December 2026)

Muhammad asked to apply the Step 01 learner-test findings (`step-01-learner-test.md` in the project files) to similar spots here. Applied to the README, waiting for his review.

| Where | Finding from the Step 01 test | Fix in Step 02 |
| --- | --- | --- |
| Intro + 1 | The main chat can't write or read files on the web ("can't reach your Mac") | Instruction 1 starts one thread, **Step 02 page**, for the whole step; instructions 2–4, 6 and the ChatGPT compare are pasted there. The main chat only starts it and sends the fresh-thread test |
| 3 | Ctrl/Cmd+F fails on long quotes in the raw .md (bold marks); the policy bolds most numbers | Search 3 or 4 words from the middle of the quote, in the fork on GitHub |
| 3 | The coordinator filled the learner's column itself | Prompt: "never fill it yourself: I give the verdicts" |
| 3, 5, Check it | A run added a hint the source didn't support | "Does the bullet say all the line says, and nothing more?"; "Does any answer add something the page doesn't say?" |
| 5 | Incognito keeps connectors and web search on (a connector answered from another company's policy); no New chat inside incognito | Prompt adds "no tools, connectors or web search"; how to start a fresh one (X, then the ghost icon) |
| 6 | A fresh thread may already do it before the rule; the main chat's summary hides the detail | Ask Ben's question in a fresh thread **before** adding the rule, then again after; read the thread's own reply. Check it box updated |
| — | Code tool missing; model compare by Retry; "ask me, don't choose for me" | Not applicable: Step 02 runs no code, compares no models, and has no prompt where Claude could choose for the learner (the rule line is "show it, don't add it") |

## Lean pass (15 December 2026, Muhammad: "improve, then we finalize to 04")

Every check, competency, prompt and link kept; only wording cut. Why: 2 paragraphs → 3 lines. What you will learn/make and Key concepts: shorter lines, same items and analogies. Instruction 1 absorbs the "one thread" intro; prompts lose repeats ("never commit or push" said once, in the thread's first prompt). The four quick checks and Check it boxes are one line each. Practice questions and everything after are byte-identical.

Words before Practice questions: **1,768 (original) → 2,376 (first edit) → 2,163 now.** Still about 400 more than the original, because the prompts now do the recording, the reflection is asked one question at a time, and the quick checks are spelled out; the learner's work went down (the check is about 20 minutes, not an hour). Fast track kept as someone set it in the repo (1, 2, 3, 5 and 6: instruction 1 now starts the thread). Step time unchanged: full route about 2 to 2½ hours, core path about 1 hour.
