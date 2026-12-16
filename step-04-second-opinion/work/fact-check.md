# Fact check: Copperleaf Supply bank summary, as of Monday 2 November 2026

**Summary checked:** `bank-summary.md` (after Round 2)
**Checked by:** Claude, AI second-opinion review, Wednesday 16 December 2026
**Rosa's check and sign-off:** not yet done (Rosa, Finance Manager, must check this herself before she signs)

This is an AI check of every figure and policy claim in the summary against its sources. It is not a signature. Nothing here has been sent to the bank.

## Figures traced to figures.csv

| Item in the summary | Summary figure | How it was checked | Result |
| --- | ---: | --- | --- |
| Total owed | 36,878.25 (40 invoices) | Sum of all 40 open_amount rows | Matches |
| Overdue | 18,849.70 (16 invoices) | Sum of the 16 rows with days_overdue above 0 | Matches |
| Not yet due | 18,028.55 (24 invoices) | Sum of the 24 Not yet due rows | Matches |
| 1 to 30 days | 12,441.91 (11 invoices) | Sum of the 11 rows in band 1-30 | Matches |
| 31 to 60 days | 3,908.97 (3 invoices) | Sum of the 3 rows in band 31-60 | Matches |
| 61 to 90 days | 1,414.76 (1 invoice) | INV-4141 | Matches |
| Disputed | 1,084.06 (1 invoice) | INV-4199 | Matches |
| Bands add back | 18,849.70 | 12,441.91 + 3,908.97 + 1,414.76 + 1,084.06 | Matches |
| Totals reconcile | 36,878.25 | 18,849.70 + 18,028.55 | Matches |
| Largest exposure | Harbourline Hotels Group, 10,211.79 (5 invoices, all overdue) | Sum of its five rows (INV-4141, 4161, 4193, 4207, 4238). Harbourline is the largest customer by total balance. | Matches |
| Oldest Harbourline invoice | INV-4141, 72 days past due | days_overdue column | Matches |

## Figures from other sources

| Item | Summary figure | Source | Result |
| --- | ---: | --- | --- |
| Harbourline credit limit | 25,000 | customers.csv, customer C001 | Matches |
| Share of limit used | about 41 percent | 10,211.79 / 25,000 = 40.8 percent | Matches (rounded) |

## Policy claims traced to credit-and-collections-policy.md (version 4.0)

| Claim in the summary | Policy section | Result |
| --- | --- | --- |
| Standard terms are 30 days from invoice date | 2.1 | Matches |
| Reminders at 7, 21, 35 and 45 days past due; final notice signed by the Finance Manager at 45 | 5.1 | Matches |
| Account goes on hold at 60 days | 5.1 and 4.1 | Matches |
| Hold when any invoice is over 60 days overdue, or balance over 10 percent above limit | 4.1 | Matches |
| Credit Controller proposes a hold; Finance Manager approves | 4.3 | Matches |
| No new orders delivered on credit while on hold | 4.2 | Matches |
| Only the Finance Manager can lift a hold, once cause cleared or written payment plan agreed | 4.4 | Matches |
| Reminders stop for a disputed invoice; other invoices still chased | 6.2 | Matches |

No superseded rule from Appendix A (version 3.2) is used.

## Hold test on 2 November 2026

- Harbourline Hotels Group meets the hold test: INV-4141 is 72 days overdue (over 60).
- No other customer has an invoice over 60 days overdue.
- No customer's balance is more than 10 percent over its limit. The closest is The Lantern Room at about 93 percent of its limit (6,484.91 of 7,000), which is not over.
- The summary does not say whether Harbourline is already on hold. The figures do not show it, and the summary says so.

## Open items

1. Round 1 criterion 4 said no other account is "near its limit". The Lantern Room is at about 93 percent, so that sentence in rounds.md should be reworded. Not changed here.
2. Round 2 criterion 5 is graded 2. The summary still refers to policy section numbers, which a bank reader cannot look up. Not changed here.

## Sign-off

Checked by Rosa, Finance Manager: ____________________   Date: ____________

Not signed. Not sent.
