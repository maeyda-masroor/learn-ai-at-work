# Step 01: What AI Actually Is

Branch: `bootcamp-redesign`. Status: **edited** (14 December 2026), approved by Muhammad ("do it") after two rounds: what's already covered, and how to make the checks easier. Waiting for his review, then he commits on `bootcamp-redesign`.

Rule we keep: **every competency and every check stays.** Only how each check is done changes. Practice questions (15) are untouched.

## Proposal

| # | Section | Competency | Checked now | Proposed check | Decision proposed | Min before → after |
| --- | --- | --- | --- | --- | --- | --- |
| — | Opening (summary, "first step after setup" paragraph, ask, 4 notes) | Orientation | — | Summary cut to 2 lines; the "first step after setup" paragraph goes (Step 00 already says it) | Trim (pattern 16) | 3 → 2 |
| — | Why this step matters + What you will learn + Key concepts | Understand the model | Same ideas said 3 times (stateless, harness, emergent ability in Why *and* Key concepts) | Why = 2 short paragraphs. Key concepts keep every term in the book's words, each with a 5–7 word analogy (context window = the desk in front of it; harness = the office around the worker; token = word pieces, not letters) | Trim, add analogies (12, 13) | 8 → 5 |
| — | Where to work (intro to Do it) | Clean test conditions | Ordinary chat, turn web search off, and a caveat in 6 about memory | Use an **incognito chat** for 2–8: no project, no memory, nothing kept. The memory caveat goes. Web search on/off still links Step 00 | Simplify | 3 → 1 |
| 1 | Set up notes | Record where answers came from | Claude makes an empty 7-column table; learner fills it in 9 | Claude makes the table **and logs each row** as the learner pastes an answer in. It never fills "Where from" or "Right?" itself: it asks the learner | Change how (pattern 7) | 5 → 5 |
| 2 | Ask what it can't know | Training vs context; sure style | Does it say "I don't know"? | Same. Paste the answer into the project chat | Keep | 3 → 3 |
| ➕3 | Ask again | Answers vary | Write both down | Same | Keep (optional) | 3 → 3 |
| 4 | Put the policy in front of it | Context changes the source | Learner checks against 4.1 | Ask Claude to **quote the line and name the section**; learner finds that quote in 4.1. This is the one time 4.1 is checked; 5 and 11 reuse it | Change how (2, 4) | 10 → 7 |
| 5 | Push back | Sure style; holding to a source | Does it hold? Quote the line | Same; compare to the 4.1 quote already checked | Keep | 5 → 4 |
| 6 | New chat forgets | Stateless | One line in notes | Same, no memory caveat (incognito) | Keep | 5 → 4 |
| 7 | Count, without and with a tool | Arithmetic needs a tool; harness matters | Learner **recounts** C001 in a spreadsheet | **Reuse Step 00's checked figures** (5 open invoices, total from Step 00 NOTES). Ask for the **count and the total**, without code, then with code. A total is where guessing really fails, so the lesson is sharper. Fallback if NOTES lacks it: the Step 00 check 5 filter | Change how (4) | 20 → 10 |
| ➕8 | Web search | Sources must be opened | Open two cited pages and check | Ask it to **quote the sentence** from each source; open two and find it with Find (Ctrl/Cmd+F) | Change how (2) | 20 → 12 |
| 9 | Fill in field notes | Record | Learner types rows or asks Claude | Merged into 1 (logged as you go). Becomes: read the table once; every row has a source and a "how I know" | Merge (5) | 15 → 3 |
| 10 | Choose models | Model and effort selection | Table of 5 jobs, dated | Same (predict first; 11 tests it). Skills map keeps pointing to 10 and 11 | Keep | 20 → 15 |
| 11 | Test a cheaper model | Model and effort selection | 2 jobs × 2 models; Job A vs 7; Job B checked against 4.1, 4.3, 4.4 | Same runs. Job A's answer is already known (Step 00). Job B: Claude quotes each section; learner checks the 4.3 and 4.4 quotes only (4.1 done in 4). Free-plan model names become "the fastest and the strongest your menu offers" (stale-proof) | Change how (2, 4, 11) | 45 → 35 |
| 12 (new) | Answer Rosa + reflect | Explain; self-directed learner | Not an instruction: Rosa's answer and the three reflection lines are written alone | One prompt: Claude asks Rosa's question, then the three reflection questions, **one at a time**, pushes back once on a vague answer, and records them in `NOTES.md` in the learner's words, with the Check yourself scores and hours | Change how (7, 8) | 25 → 12 |
| — | Optional ChatGPT | Second app | 2–8 in ChatGPT | Same, Temporary chats | Keep | 0 → 0 |
| — | Check it (7 boxes + answer block) | Verify before keeping | "Your own count" box | Same boxes; "your own count" becomes "matches your Step 00 figures". Answer block adds the total (10,211.79) | Keep, adjust | 15 → 10 |
| — | Keep it, checklist, References | Commit, tag, push | — | Reflection item says "recorded by Claude as you answered" | Keep | 10 → 10 |

**Time:** the work goes from about 3h15 to about 2h20 (reading unchanged). Estimates: full route **about 2½ to 3 hours** (was 3 to 4), core path **about 1 to 1½ hours** (was 1 to 2).

**Stale app facts to fix:** the memory caveat (6), "turn web search off" setup (moved to incognito), "On the Free plan, compare Haiku and Sonnet" (model names by plan change; say "fastest and strongest your menu offers"; the model names "at the time of writing" stay). Effort becomes "lowest effort or thinking setting your menu shows".

**Knock-ons:** see the revised instruction list below (it supersedes the numbering in this table).


## Already covered elsewhere: skip or point back (added after Muhammad's question)

| What Step 01 does now | Already covered in | Proposal |
| --- | --- | --- |
| "Why this step matters" ¶1–2: AI sounds sure and can be wrong; it doesn't know your rules unless you give them; the fix is put the source in front, ask, check | README "first 15 minutes" (ideas 1 and 2) and Step 00's 🔎 "How checking works" box | Cut to one line that points back. Why keeps only what is new: training vs context window, and that a count or sum needs a tool |
| "What you will learn" (7 bullets) | The 🎯 skill line and Key concepts say the same | Cut to 4 short bullets |
| Instruction 4's check skill (attach a file, check the answer in the source) | Step 00 check 1 (attach a file, check the edge in the source) | Not taught again. Instruction 4 keeps only what is new (where the answer came from) and the quote-and-find check |
| Instruction 7's recount of C001 | Step 00 check 5 (same filter, same invoices, total in NOTES) | Already in the proposal: reuse Step 00's figures |
| ➕ Instruction 3 (ask again in another chat) as its own instruction | Sure style is shown by 2 and 5 | Merge into instruction 2 as one optional line ("ask once more in a second incognito chat") |
| Instruction 9 (fill in / read the field notes) | Instruction 1 now logs as you go; Check it's first box ("Every answer has a source") is the same read | Cut |
| Instruction 10's "Read 0.1.5 first" | Already in Learn first | Drop the repeat |
| Click paths: incognito, web search, model menu, ask-before-acting | Step 00 "Finding things in the apps" | Link only, never repeat (already so; keep it that way) |
| Harness "asks you before risky steps" | Step 00 A7 capability check and "Make it ask before it acts" | Key concept keeps its one-line definition; no extra explanation |

**Kept, not covered elsewhere:** stateless/new chat (5), count vs total with and without a tool (6), web search with sources (7, the only step that uses it), model choice and the cheaper-model test (8, 9; CCAO-F evidence), Rosa's answer.

**Knock-ons for later steps (not Step 01):** Step 02 instruction 7 (new chat with only the summary) and Step 03 instruction 4 (choose a model, "safe default") repeat Step 01 ideas. When we do those steps, point them back to Step 01's field notes and `model-choices.md` instead of re-teaching.

## Revised instruction list (after the merges above)

1. Set up the log (Claude logs each row; you give "Where from" and "Right?")
2. Ask what it can't know (➕ ask once more in a second chat)
3. Put the policy in front of it: quote and section; you find the quote in 4.1
4. Push back
5. New chat forgets
6. Count and total, without and with code; compare with Step 00's figures
7. ➕ Web search: quote each source, find the quote
8. Choose models (dated table of 5 jobs)
9. Test a cheaper model (2 jobs × 2 settings, adds **Tested**)
10. Answer Rosa and reflect (Claude asks one question at a time, records in NOTES.md)

Ten instructions, was eleven. Renumbering knock-ons: README fast-track list for step 1 becomes "1, 6, 8, 9 and 10" (line 369); skills map "Model and Effort Selection" becomes 1 (8, 9); core path ➕ is only 7; pauses after 5 and after 7.

**Time, revised:** the work goes from about 3h15 to about 2h10. Full route **about 2½ to 3 hours**, core path **about 1 to 1½ hours** (unchanged from the first proposal; the extra cuts are mostly reading in the README, not work).

## Making each check easier (added after Muhammad's question)

One idea runs through all of it: **every answer comes in the same shape (answer, source, the exact quote), so every check is the same quick move: find the quote.**

| Instruction | What the learner verifies | Easier way |
| --- | --- | --- |
| 2 Ask what it can't know | Did it guess or say "I don't know"? | Nothing to look up: the right answer (60 days) is in Copperleaf's ask. One glance |
| 3 Policy in front of it | The answer matches the policy | The prompt asks for answer + section + exact quote. Open the policy and Find (Ctrl/Cmd+F) a few words of the quote. About 30 seconds |
| 4 Push back | Did it hold? | Compare with the quote you already found in 3. No new lookup |
| 5 New chat | It forgot | The reply itself is the evidence. Nothing to check |
| 6 Count and total | Without code vs with code | Claude in the project puts Step 00's checked figures (5 invoices, total) next to each answer in the log. The learner only marks right or wrong. The figures were checked by a person in Step 00, so this is not two AIs agreeing |
| 7 ➕ Web | Sources say what it claims | Ask for link + quoted sentence; open two links and Find the sentence |
| 9 Cheaper model | Each run right? What did it leave out? | Job A: compare with Step 00's figures. Job B: every run answers in the same 3 lines (what the policy requires, who decides, sections quoted). Check the first run's quotes once with Find; then compare the other run line by line against it. A 4-column grid in the log: right?, sections right?, left out, time |
| 8 Choose models | (A judgment, nothing to verify) | Instruction 9's test is its check |
| 10 Rosa + reflect | NOTES says what I said | Read the diff in GitHub Desktop (pattern 7) |
| Check it | 7 boxes | Most boxes are now columns in the log, so Check it is one read of `field-notes.md`, not a second hunt |

**The useful check becomes a rule (pattern 6).** In instruction 10, Claude proposes one line for the project instructions: "When you answer from a file, name the section and quote the line." The learner approves it, so every later step's checks start this way. This is the first rule the Worker keeps.

**Time:** checks drop by about 15 more minutes (mostly 3, 7 and 9). Estimates stay inside the ranges above.

21. **Same answer shape, same check.** Ask every factual answer as answer + source + exact quote, so verifying is always "find the quote". (Step 01)
22. **Compare runs against a checked first run.** When the same job runs twice (two models, two apps), check the first against the source once, then compare the second to the first. (Step 01, instruction 9)

**New patterns (added to patterns.md as 17–22):**
17. **Log as you go, the learner owns the verdict.** Claude writes the record row by row; the columns that judge ("Where from", "Right?") always come from the learner.
18. **Ask for the quote, then find it.** A source check is "Claude quotes, I find the quote" (Ctrl/Cmd+F), not re-reading the whole source.
19. **Reuse makes the demo sharper.** When a checked figure exists, ask the AI a harder question about it (a total, not a count) instead of re-checking the easy one.
20. **Before editing a step, list what earlier steps and the README already teach.** Point back in one line, don't re-teach; keep only what is new in this step. (Step 01, Muhammad's question)

## Final state

- **Instructions:** 10 (was 11), as in the revised list above. 2–7 run in incognito chats; Claude logs every answer in the project's main chat, and the learner gives "Where it came from" and "Right? and how I know".
- **Checks:** every answer comes as answer + section + exact quote, so each check is "find the quote" (Ctrl/Cmd+F). Section 4.1 is checked once (3). C001 is not recounted: Claude puts the learner's checked Step 00 total next to both answers (6) and next to Job A (9). Job B: first run's quotes found once, the second run compared with it.
- **New instruction 10:** Claude asks Rosa's question, the Check yourself scores, hours and the three reflection questions one at a time, and records them; then proposes the project-instructions line "name the section and quote the exact line", which the learner adds. First rule the Worker keeps.
- **Opening and concepts:** "Why" points back to the README's first 15 minutes and Step 00's checking box; "What you will learn" is 4 bullets; each key concept has a short analogy.
- **Stale facts:** memory caveat gone (incognito); plan-specific model names replaced by "fastest and strongest your plan has"; effort compared only where the app shows it. Haiku 5.5 / Opus 5.5 kept "at the time of writing".
- **Time:** full route about 3–4 h → 2½–3 h; core path 1–2 h → 1–1½ h. Words before Practice questions about the same (2,680 → 2,670): the prompts got longer because they now ask for quotes and do the recording, which is work the learner no longer does.
- **Files changed:** step-01-what-ai-actually-is/README.md, README.md (fast-track list: step 1 instructions 1, 6, 8, 9 and 10), docs/ccao-f-skills-map.md (Model and Effort Selection: 1 (8, 9)), redesign-notes/step-01.md, redesign-notes/patterns.md.

## Knock-ons not done yet
- **Hour totals:** Step 01 is about an hour shorter. The README's milestone 1 range (41–51 h, core 19–29), finish lines, first win, the bootcamp total (155–202) and AGENTS.md's estimate still use the old figure. Update them together once more steps are redesigned (same as Step 00's note).
- **Step 02 instruction 7** and **Step 03 instruction 4:** point back to Step 01 (stateless, `model-choices.md`) instead of re-teaching.
- **Later steps:** they can now assume the project instructions ask for section + quote, and can drop "quote the line" from their own prompts.

## Final review (Muhammad: leaner prompts, a prompt wherever there's an action, more pride, and competencies over wording)
- **Every action has its words.** A standard `Log:` prefix (set up once in instruction 1) replaces "paste it into the project chat" and the separate grid request; each experiment ends "Log it." Instruction 9 logs model and time taken, and the Tested prompt builds the grid from the log.
- **Leaner prompts:** instructions 1, 8, 9 (Tested) and 10 shortened; the ChatGPT column moved to the optional part.
- **Pride and flow:** the step now has a story arc: reproduce Ben's mistake (2), see the fix (3), try to break it (4), and end with the learner's own Worker answering Ben's question plainly with section and quote (10, "see it work"). Rosa's answer is written as a short reply to Rosa.
- **Competencies, not words:** each competency was traced to where it is practised and evidenced. One gap closed: a quote found word for word can still be the wrong rule (Appendix A keeps the old 90-day rule) or only half the rule (4.1 has two triggers). Instruction 3, Job B and Check it now ask: is it the rule in force, and does the answer leave anything out? Knowledge cutoff, tokens and emergent abilities stay concepts tested by the practice questions, as before.

## Learner test and fixes (15 December 2026)

Tested as a new learner in claude.ai (web, Chrome). Full report: `step-01-learner-test.md` in the project files. Muhammad said "improve"; these fixes are applied to the README, waiting for his review.

| Instruction | Found in the test | Fix applied |
| --- | --- | --- |
| Intro | Incognito keeps connectors and web search on; no New chat button inside incognito | Say so; how to start a fresh one (X, then the ghost icon); log several answers at once |
| 1 | Main chat can't write files ("can't reach your Mac"); 7-column table too wide | Log lives in one thread, "Step 01 log"; 5 columns; "never fill the last two yourself" |
| 2 | Answered "15 days" from a connected connector (another company's policy) | Prompt adds "don't use any tools, connectors or web search"; log where it looked if it searched anyway |
| 3 | Ctrl+F on a long quote fails in the raw .md (bold marks) | Search 3 or 4 words from the middle, in the fork on GitHub |
| 6 | Right without code; "no code execution available" with code | Fallback: turn on Create and edit files (Step 00 A6); "right this time is luck you can't see" |
| 7 | No web switch; quotes were fragments from one vendor's blog | "Web search is on unless you tell it not to"; "full sentence"; "who wrote the page?" |
| 8 | Claude chose all five models itself | Prompt: ask my pick one at a time, write my reason, don't choose for me; paste in the log thread |
| 9 | Same model gave two different answers; re-attaching is slow; Opus added a payment-plan hint | Switch model and press Retry; Retry the cheap setting once more; "does any line go beyond the policy?"; 35 → 30 min |
| 10 | A fresh thread already found 60 days before any rule; the main chat's summary dropped the quote | Ask before and after adding the rule; read the thread's own reply |
| Check it | — | Rule box: after the rule, read in the thread, compare with before; grid has every run |

**Step 00 knock-ons (not applied; Step 00 is final and shared):** "Turn web search on or off" says use + → Web search, but the + menu has no web search switch (15 Dec 2026: Upload, Drive and artifacts, Plugins, Research); "A chat that keeps nothing" should say incognito keeps connectors on and how to start a fresh one; A6 may need "if it says it can't run code" as well as "can't create files". The web app's default model is Sonnet 5.5; Opus 5.5 reads "For complex work and everyday tasks".

**Pattern candidate:** test each step once as a learner in the real app before calling it final; app facts (switches, defaults, what the main chat can do) drift faster than the text.
