# Step 07: The Overnight Client Job

Branch: `semester-redesign`. Status: **edited** (15 December 2026), patterns 1 to 37, no proposal round. Learner test in the real app still owed (pattern 37). Practice questions untouched. Cloud setup (instruction 3) kept in full: it is new and has nothing to check by hand.

## What changed

| Check | Before | After | Pattern |
| --- | --- | --- | --- |
| Right customers | Count them yourself | Index opens with control totals (brief asks; rule 3 also applies once copied). One filter of figures.csv (days_overdue ≥ 1): 15 invoices, 18,849.70; sort by name: 9 statements | 29, 31 |
| Every amount | Add up two balances | Harbourline's balance = Step 00 check 5 (10,211.79) | 34 |
| Every stage | Work out days and stage for each reminder | Compare with step 05's checked reminder list, invoice by invoice | 22, 4 |
| Edges | Disputed + "no reminder under 7 days" | Named edges, found by the learner: disputed-only customer, under-7-only customer, mixed customer | 3 |
| Who signs | Read the letters | Letters quote their lines (rule 1); find with Ctrl/Cmd+F | 18 |
| No personal details | Read every letter | Ctrl/Cmd+F a contact name, `@`, `bank` in two or three letters | 30 |
| Log | Learner writes morning-check.md | `Log:` in a **Step 07** thread (main chat can't write files) | 17 |
| Notes | Learner writes | Instruction 10 prompt, one question at a time | 8 |

## Worker rules travel

New in instruction 3: the cloud project's instructions get the Worker's rules 1–4 and 6 (rule 5 is already in its text). Without them, the overnight run would not quote lines, open with control totals or name the checked file.

## Fixed a pre-existing inconsistency

The brief puts disputed invoices on the statement ("in dispute") and Check it asks for that statement, but the answer box listed eight customers and left out Brickyard Bistro (C004), whose only overdue invoice is the disputed INV-4199. Answer now: **9** statements, **15** overdue invoices, **18,849.70**, of which **1,084.06** disputed (17,765.64 not disputed).

## Time

⏱️ 7–8 h → **6–7 h**; ⭐ core 4–5 h → **3½–4½ h**.

## Knock-ons

- Instruction 1 now starts a Step 07 thread; instruction 10 (Finish) is new. Semester timetable updated.
- Grader key: step 07 paragraph corrected to 9 customers / 18,849.70 incl. 1,084.06 disputed.
