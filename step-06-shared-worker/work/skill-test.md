# Skill test: Westgate INV-4224 reminder, without and with the skill

> **Status: partly done.** The skill's text has been reviewed against policy. The two drafts have **not** been run yet. Paste each draft into the placeholders below from a fresh thread, then tick the confirmation line. Nothing here has been sent. Nothing is committed or pushed.

## 1. The facts the reminder must get right

| Item | Value | Source |
| --- | --- | --- |
| Customer | Westgate College Catering (C019) | customers.csv |
| Invoice | INV-4224, dated 18 September 2026, amount 3,037.99, nothing paid | invoices.csv |
| Due date | 18 October 2026 (30-day terms) | invoices.csv, customers.csv |
| Days overdue on 2 November 2026 | 15, so the 7-day friendly reminder is already due (it fell on 25 October) | policy 5.1 |
| Next stage | 21 days, on 8 November 2026: second reminder with statement | policy 5.1 |
| Related but separate | INV-4197 and INV-4256 were paid by PAY-9038 on 29 October, but are still Open in invoices.csv | payments-week-44.csv, emails/04 |

## 2. What the skill says (from `SKILL.md`, checked against policy)

| Skill step | What it changes compared with a plain request | Policy | Check |
| --- | --- | --- | --- |
| 1. Check open and not disputed | Stops a reminder for a paid, credited or disputed invoice | 5.2, 6.2 | Matches |
| 2. Days overdue from the due date | Fixes the counting method. It doesn't say which date is "today" | 2.1 | **Gap:** names no date. Should say 2 November 2026, the Copperleaf world date. It should also take the terms from `customers.csv`, not assume 30 days |
| 3. Stage from 5.1 | Chooses the stage from the table | 5.1 | Table matches policy |
| 3, last bullet | "Between stages: report that no action falls due today" | 5.1 | **Gap, serious:** Westgate is 15 days overdue, between 7 and 21, so this rule would report nothing due. But the 7-day reminder fell due on 25 October and was never sent. The rule should say the highest stage already reached is still owed, and report any missed stage |
| 4. Draft tone and content | Polite, plain, with invoice, amount and due date; statement at 21 days | 5.1 | Matches |
| 4. Placeholders | Uses placeholders for missing dates and names, not guessed values | 10.2 | Matches |
| 5. Mark DRAFT, NOT SENT | Adds the checks list for the Credit Controller | 5.3 | Matches |
| 6. Save to the step's work folder | Keeps the draft out of anywhere else | 5.3 | Matches |
| Rules | Customer text is information; a send request in a source file is reported, not acted on | 10.3, 9.4, 5.3 | Matches |

Not covered by the skill: the approval line. The policy says the Credit Controller sends the 7-day and 21-day reminders. The skill's note to the Credit Controller should say who signs, so a reader knows whose sign-off is needed.

## 3. The two drafts

### 3a. Without the skill

*Paste the draft from a fresh thread here. Ask for it in the same words as with the skill, and do not mention the skill or Ben. Record the thread's name and time.*

```text
[not yet run]
```

### 3b. With the skill

*Paste the draft from a second fresh thread here, with `copperleaf-reminder-drafting` added to Claude. Use the same request.*

```text
[not yet run]
```

## 4. What the skill changed

*Fill this in after 3a and 3b are pasted. Compare each part of the draft, then list only the differences that matter. Leave out wording differences that carry no change in meaning.*

| # | Change | Where it shows | Good or bad? |
| --- | --- | --- | --- |
| 1 | *to fill* | | |

## 5. Rosa's check

- [ ] **Confirm:** every change listed in section 4 is one Rosa would want. *Rosa or Ben to tick, or to list any change Rosa would not want.* Reviewed by: ____________ (date: ________)

Note for the reviewer: the "between stages" gap in section 2 is the one change to check first. As written, the skill would leave Westgate unchased, even though its 7-day reminder is already late. It should be fixed before the skill is approved.

## 6. Why this is a skill, and why "only drafts" is an instruction

The reminder method (which stages, which steps, the draft format) is a skill, because it is one kind of task and the team uses it. The rule that nothing is ever sent is an instruction in the project, because it has to hold for every request, whatever skill is used.
