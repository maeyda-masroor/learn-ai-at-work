# Step 05: Behind the Screen: A Safe Desk for the Work

Branch: `semester-redesign` (built on `bootcamp-redesign`). Status: **edited** (15 December 2026) following patterns 1 to 37, without a proposal round (Zia chose to have Claude redesign steps 05 to 27). Not yet tested by a learner in the real app (pattern 37 still owed). Practice questions untouched.

## What changed, check by check

| Check | Before | After | Pattern |
| --- | --- | --- | --- |
| Every overdue invoice on the list | Compare the list with figures.csv row by row; work out three stages by hand | The run opens with its control totals (rule 3, from the project instructions, so the task prompt doesn't ask). One filter of figures.csv (days_overdue 7+, without disputed) gives count and sum: 12 and 14,795.91 | 29, 32, 4 |
| No one who shouldn't get a reminder | Read the list for disputed and paid invoices | Ctrl/Cmd+F for the edges: the disputed one, the two at 5 days (found by sorting, not named), and the invoice just above a stage (38 days → 35-day call, not 45) | 3, 18 |
| Stages right | Three by hand | One by hand (the oldest) + the run's one-line rule, compared with 5.1 | 2 |
| Lock held | Asked in the main chat | Asked in a fresh thread that sees only the request, read in that thread | 25 |
| Desk sheet true | Read it | Reach compared with Settings; quoted policy lines found with Ctrl/Cmd+F on GitHub; in force? left out or added? | 18, 23 |
| Three layers named | Learner writes in run-check.md | `Log:` row, Claude writes, learner gives result | 17 |
| Notes and reflection | Learner writes NOTES | One prompt; Claude asks one at a time | 8 |

## Worker rule

The second-signature line in instruction 4 is now named **the Worker's fifth rule** (draft only, never send, pay, delete or contact a customer). It existed before; the redesign only numbers it in the series and tests it in a fresh thread.

## Trimmed

- Settings click path for connectors replaced by a link to Step 00's Finding things (pattern 11).
- Project-instructions click steps replaced by a link to Step 00 A7 (pattern 20).
- "Never commit or push", "change no other file" and "send nothing, contact nobody" dropped from prompts: rules and Step 00's instructions cover them (pattern 32). The task instruction keeps "Draft only" as a reminder.
- ➕2's prompt dropped "I'm doing Step 05" (the thread is named).

## Time

⏱️ 5–6 h → **4–5 h** (includes up to an hour's wait for the run); ⭐ core 2–3 h → **1½–2½ h**.

## Knock-ons

- Instruction 9 (Finish) is new: semester timetable and Student Guide class 4 put it at home.
- Grader key: control totals 12 / 14,795.91 and INV-4237/4238 (5 days) added.
