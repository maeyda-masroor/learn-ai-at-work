# Shared-file changes (15 December 2026)

The knock-ons that Steps 00 to 04 listed but did not apply to shared files, done in one pass. Hour totals in README and AGENTS are deliberately not touched (done together later).

## Main chat can't reach the files: file work runs in a thread
The Step 01 learner test (claude.ai web) showed the project's main chat can't read or write the folder ("can't reach your Mac"); threads can.
- `copperleaf/README.md`, Talk it through: the prompt starts a thread, **Copperleaf quiz**, and the learner answers there (was "Answer here, without starting a thread"). Step 03 instruction 2 says to open that thread.
- Step 00 check 5: starts a thread, **Step 00 checks**; the learner reads its answer there.
- Step 00 check 7, the quick question: now one the coordinator can answer without files ("what do this project's instructions say about committing and pushing? Quote the line"), checked against Memory → Project instructions. Still teaches "quick questions don't need a thread".
- Step 00 Part C: starts a thread, **Step 00 notes**; Part A's answer goes in the thread's brief.
- AGENTS.md: new rule in "How learners work": file work runs in a thread; "Answer here" only for questions that need no files.
- Not changed: Step 03 practice question 14 (coordinator answers "how many files" itself). It tests the book's idea; may be worth a look by the authors.

## Step 00 Finding things (from the Step 01 learner test, Steps 03 and 04)
- Incognito: still uses connectors and web search, so say "no tools, connectors or web search"; to start another, X then the ghost icon.
- Web search: on unless you tell it not to; no switch in the + menu (15 Dec 2026).
- Choose a model: the menu sets the chat you're in; threads use Project settings → General → Threads unless the brief names a model; points to Step 01's `model-choices.md` (was "Step 03 names a safe default").
- New section: Artifacts tab and Share (private by default; Free plan may offer less).
- A6: "can't create files or run code".
- Header: rechecked date added. AGENTS Step 00 description lists artifacts and the A6 wording.

## Instruction numbers
- README fast track and Step 02's 🚀 note: step 2 = 1, 2, 3, 5 and 6 (1 starts the step's thread, so it can't be skipped; Step 02's notes had 2, 3, 5, 6).
- Skills map: Prompt Construction 3 (4, 5); Output Adaptation main 4 (4 to 6), also 2 (1); Model and Effort also 3 (3, 5); Context and Memory also 1 (5) (missed in Step 01: "new chat" moved from 6 to 5); Connector also 4 (9, optional).
- Student guide class 2: in class step 1 1–8 and step 2 1–3; at home step 1 9–10 and step 2 4–6; one line that each step ends with a Worker rule. Class 3: step 3 description (README, quiz, control totals), in class "warm-up 4", step 4 instructions 1–3.
- AGENTS: Dr. Gilsdorf "instruction 5a"; coordinator diagram in Step 00 check 7 only; new checking rule "Checks become the Worker's rules" listing rules 1–4.

## patterns.md
Step 02's candidates went in as 26–28; Step 03's became 29–32 and Step 04's 33–36. New 37: test each step once as a learner in the real app. References in step-02/03/04 notes updated.

## Not done (outside this repo or for the authors)
- take-charge-of-your-own-learning.md in the other three programs: mirror "Claude asks and records" when the redesign is accepted.
- Step 00 setup-map diagram says the project is "on your folder and fork": needs redrawing.
- Hour totals (milestones, finish lines, first win, 155–202 h, AGENTS estimate).
