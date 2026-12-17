# Statement pack index, 2 November 2026

**DRAFT, NOT SENT.** Nothing in this pack has been sent. Every reminder needs Rosa's check and signature (or the Credit Controller's, for 7 and 21 days).

| customer_id | Customer | Balance | Stage | Reminder file | Statement file |
| --- | --- | ---: | --- | --- | --- |
| C001 | Harbourline Hotels Group | 10,211.79 | 45 days, final notice (Finance Manager signs) | C001-harbourline.md (in same file) | C001-harbourline.md |
| C004 | Brickyard Bistro | 1,880.25 | none (only overdue invoice is in dispute) | none | C004-brickyard.md |
| C005 | Morning Tide Coffee | 1,539.89 | none (oldest overdue invoice 5 days) | none | C005-morning-tide.md |
| C009 | Pocket Espresso Bar | 339.22 | 21 days, second reminder with statement | C009-pocket-espresso.md (in same file) | C009-pocket-espresso.md |
| C010 | Riverside Deli | 1,144.43 | 7 days, friendly reminder | C010-riverside.md (in same file) | C010-riverside.md |
| C019 | Westgate College Catering | 4,699.53 | 7 days, friendly reminder | C019-westgate.md (in same file) | C019-westgate.md |
| C024 | Maple Court Care Home | 2,417.84 | 7 days, friendly reminder | C024-maple-court.md (in same file) | C024-maple-court.md |
| C025 | Fig & Honey Patisserie | 1,316.03 | 7 days, friendly reminder | C025-fig-and-honey.md (in same file) | C025-fig-and-honey.md |
| C030 | Seven Bridges Hostel | 341.14 | 7 days, friendly reminder | C030-seven-bridges.md (in same file) | C030-seven-bridges.md |

## Needs a person

- **C001 Harbourline, 60-day hold.** Invoice INV-4141 is 72 days overdue, past the 60-day hold trigger (policy 4.1, 5.1). The Credit Controller proposes the hold and the Finance Manager approves it (4.3). The Owner must be told the same day, because the credit limit (25,000) is above 10,000. No hold is drafted.
- **C001 Harbourline, 35-day phone call.** Invoices INV-4193 (38 days), INV-4161 (58 days) and INV-4141 (72 days) have passed the 35-day phone call stage. The Credit Controller makes the call (5.1). No call is drafted.
- **C009 Pocket Espresso, 35-day phone call.** Invoice INV-4196 is 37 days overdue. The Credit Controller makes the call (5.1). No call is drafted.
- **C004 Brickyard, disputed invoice.** INV-4199 (1,084.06, 33 days overdue) is in dispute, so no reminder is drafted (6.2). Please check that the dispute was logged within 2 working days (6.1). The three files in this run don't show the dispute record.
- **Policy wording.** Section 4.1 says a hold applies at "more than 60 days overdue", while 5.1 says 60 days. INV-4141 is past both, so the outcome is the same here.
- **No approved templates.** Policy 5.2 refers to approved reminder templates, but none is in the files. All reminder wording is plain and marked "Wording not checked against an approved template."
- **Final notice has no payment date or method.** I didn't invent one, and the brief says no bank details. The Finance Manager may want to add a date.
- **C025 Fig & Honey letter.** The friendly reminder lists INV-4245 (2 days overdue) as well as INV-4234 (8 days). It has not reached the 7-day stage on its own. I included it because the brief says to list all non-disputed overdue invoices. Decide whether to keep it.
- **Figures source.** I used the step 02 `figures.csv`, as the brief says. It shows negative days overdue for invoices not yet due, and I used those values as written. The step 03 checked copy is not used in this pack.
- **Brickyard.** It is included as a statement-only customer, because its only overdue invoice is disputed. Under the brief as saved, the pack has nine customers, not eight.

## Run notes

- **Finished:** 17 December 2026, 04:41 UTC, from the sandbox clock. This is not your computer's local time.
- **Files read for the pack:** `step-05-overnight-client-job/work/brief.md`, `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv`, and `copperleaf/policies/credit-and-collections-policy.md`.
- **Also opened earlier in the session, not used for the pack:** `step-05-overnight-client-job/README.md`, and the step 03 checked copy `step-03-behind-the-screen/start/figures.csv`, read to compare with the step 02 file.
- **Folder listings only, no files opened:** the names in `copperleaf/` (emails, archive, payments, invoices), to find the files I needed. None of their contents were read for this pack.
- **Not sure of:**
  - whether the step 02 figures passed their checks, which decides whether they are the right source (see Figures source above);
  - whether the Brickyard dispute was logged on time;
  - whether the final notice should carry a payment date;
  - whether Fig & Honey's 2-day invoice belongs in its letter.
- **Checks I ran:** I recomputed every balance and every total by adding its rows. I checked each overdue invoice's days overdue against its due date as of 2 November 2026, and all matched. I found no balance more than 10 percent over its credit limit.
