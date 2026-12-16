# Step 04 goal: one-page bank summary

**Goal.** A one-page summary of what Copperleaf Supply's customers owe, written for Copperleaf's bank, as of Monday 2 November 2026. Rosa signs it only if every figure is right.

**Sources.** Every invoice figure comes from `step-02-three-deliverables/work/claude/figures.csv`. Every policy claim comes from `copperleaf/policies/credit-and-collections-policy.md` (version 4.0 only). Nothing else.

Each criterion is graded 1 (not yet), 2 (meets) or 3 (exceeds).

## 1. Totals

- **1 (not yet):** the total owed or the overdue total is missing, does not match the sum of the open amounts in figures.csv, or is not dated.
- **2 (meets):** both totals match figures.csv to the cent and are dated 2 November 2026.
- **3 (exceeds):** as 2, and the summary says how many invoices make up each total and that the disputed invoice is included.

## 2. Overdue by age band

- **1 (not yet):** a band is missing or wrong, the bands do not add back to the overdue total, or the disputed invoice is placed in a band.
- **2 (meets):** each band (1 to 30, 31 to 60 and 61 to 90 days overdue) shows its amount and invoice count from figures.csv, the disputed invoice is shown on its own, and the bands add back to the overdue total.
- **3 (exceeds):** as 2, and the not-yet-due amount is shown separately, so the bands, the overdue total and the total owed all reconcile on the page.

## 3. Largest single exposure

Exposure means a customer's whole open balance, due and not yet due. Work it out by adding each customer's invoices, not by taking the largest single invoice.

- **1 (not yet):** names a customer that is not the largest, or names only the largest single invoice.
- **2 (meets):** names the largest customer, with the correct total balance and the number of invoices that make it up.
- **3 (exceeds):** as 2, and says how much of that balance is overdue and whether it is above the customer's credit limit in customers.csv.

## 4. Credit policy and late accounts

- **1 (not yet):** states a rule that the policy has superseded (see Appendix A), describes an account as already on hold without evidence, or does not say what the policy does with late accounts.
- **2 (meets):** states the hold rule (any invoice more than 60 days overdue, or the balance more than 10 percent over the credit limit) and the reminder steps (sections 4 and 5), names each account that meets the hold rule on 2 November, and says a hold needs the Finance Manager's approval.
- **3 (exceeds):** as 2, and says what happens to a disputed invoice (reminders stop for that invoice only, section 6.2) and states what the summary does not decide.

## 5. Plain and bank-ready

- **1 (not yet):** contains internal file names, AI or bootcamp terms, codes or jargon a bank reader would need explained, bank details or the names of customer contacts (policy 10.1), or runs past one page.
- **2 (meets):** a bank reader can follow every line without help. Each term is common banking language or is defined in a few words on the page. There are no internal file names, AI references, bank details or contact names, and it fits one page.
- **3 (exceeds):** as 2, and each figure has a short plain source line (for example, "from Copperleaf's accounts receivable records as of 2 November 2026"), and the page reads as a finished summary, not a working note.

## Pass rule

Every criterion must be at least 2, and every figure must trace to figures.csv. A figure that does not trace outweighs any grade.
