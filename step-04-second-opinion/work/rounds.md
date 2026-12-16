# Step 04 rounds

## Round 1

Reviewer: second opinion on `bank-summary.md`, graded against `goal.md`. Summary not edited.

### Grades

**1. Totals: 3 (exceeds)**
- Earns it: "Total owed: 36,878.25 across 40 open invoices." and "Overdue: 18,849.70 across 16 invoices, about 51 percent of the total owed. This includes one disputed invoice."
- Both totals match figures.csv to the cent, the invoice counts are stated, the disputed invoice is said to be included, and the page is dated in its heading "as of Monday 2 November 2026".

**2. Overdue by age band: 3 (exceeds)**
- Earns it: the table rows "1 to 30 | 12,441.91 | 11", "31 to 60 | 3,908.97 | 3", "61 to 90 | 1,414.76 | 1", "Disputed (not banded) | 1,084.06 | 1", and "Total overdue | 18,849.70 | 16".
- The bands add back to 18,849.70. The not-yet-due amount (18,028.55) sits in the Totals section, so the bands, overdue total and total owed all reconcile on the page (18,849.70 + 18,028.55 = 36,878.25).

**3. Largest single exposure: 2 (meets)**
- Earns it: "Harbourline Hotels Group owes the most: 10,211.79 across 5 invoices, all of them overdue."
- Correct customer, correct balance (sum of its five invoices), correct invoice count.
- Loses the third grade: the summary never compares the balance with the credit limit. customers.csv gives Harbourline a limit of 25,000, so the balance is about 41 percent of the limit. The summary doesn't say this.

**4. Credit policy and late accounts: 2 (meets)**
- Earns it: "Hold: an account goes on hold when any invoice is more than 60 days overdue, or its balance is more than 10 percent over its credit limit (section 4.1). The Credit Controller proposes a hold and the Finance Manager approves it (section 4.3)." This matches policy v4.0 and is not the superseded 90-day rule in Appendix A. The reminder days (7, 21, 35, 45, and 60 for hold) match section 5.1. Disputed-invoice treatment matches 6.2.
- Names the one account that meets the hold rule on 2 November. I checked every customer's balance against its limit; Harbourline is the only account with an invoice over 60 days, and no other account is near its limit.
- Loses the third grade: "The figures do not show whether a hold is already in place" says what the figures cannot show, not what this summary does not decide. A third grade needs a line such as "This summary does not decide whether Harbourline goes on hold."

**5. Plain and bank-ready: 1 (not yet)**
- Loses it: the final line "**Sources:** step-02-three-deliverables/work/claude/figures.csv; copperleaf/policies/credit-and-collections-policy.md" contains internal file names and a bootcamp step name. A bank reader cannot use either.
- Otherwise the page is plain. Overdue and age band are defined, roles are used in plain banking terms, no bank details or contact names appear, and it fits one page.

### Pass rule

Not passed. Criterion 5 is 1, and the pass rule needs every criterion at 2 or more. All figures trace to figures.csv, so the failure is the one criterion, not a figure.

### Figure check (figures.csv)

Every figure matches, checked by re-adding the rows:
- Total owed 36,878.25 across 40 invoices. Matches.
- Overdue 18,849.70 across 16 invoices. Matches.
- Not yet due 18,028.55 across 24 invoices. Matches.
- Bands: 1 to 30 = 12,441.91 (11); 31 to 60 = 3,908.97 (3); 61 to 90 = 1,414.76 (1); disputed INV-4199 = 1,084.06 (1). Match.
- Harbourline: 10,211.79 across 5 invoices (INV-4141, 4161, 4193, 4207, 4238). Matches. Oldest INV-4141 at 72 days overdue. Matches.

No figure fails to trace.

### Three changes that would most improve it

1. **Replace the Sources line with plain source names.** For example: "Sources: Copperleaf Supply's accounts receivable records as of 2 November 2026; Copperleaf Credit and Collections Policy, version 4.0." This clears criterion 5 and the pass rule on its own.
2. **Give Harbourline's credit limit and its overdue share.** Add: "Its credit limit is 25,000, so the balance is about 41 percent of the limit. All 10,211.79 of it is overdue." This takes criterion 3 to 3.
3. **State what the summary does not decide.** Add one line: "This summary does not decide whether Harbourline goes on hold; that decision belongs to Copperleaf's Finance Manager." This takes criterion 4 to 3, and it also makes the page clearer for a bank reader.

### Note for the author (not graded)

The summary describes Copperleaf's internal reminder schedule and hold triggers. Confirm that Rosa is happy for the bank to see that level of internal policy before it is signed.

## Round 2

Reviewer: second opinion on `bank-summary.md` after the three Round 1 changes, graded against `goal.md`. Summary not edited.

### Grades

**1. Totals: 3 (exceeds)**
- Unchanged from Round 1 and still correct. Both totals match figures.csv, each states its invoice count, the disputed invoice is said to be included, and the heading dates the page 2 November 2026.

**2. Overdue by age band: 3 (exceeds)**
- Unchanged from Round 1 and still correct. The bands add back to 18,849.70, the disputed invoice sits on its own row, and the not-yet-due amount in Totals reconciles the page to 36,878.25.

**3. Largest single exposure: 3 (exceeds)**
- Earns it: "Its credit limit is 25,000, so the balance is about 41 percent of the limit. All 10,211.79 of it is overdue." The overdue amount is stated, and the comparison with the limit is now on the page.
- Check: 10,211.79 / 25,000 = 40.8 percent, which rounds to 41. The summary implies the balance is below the limit. Saying "within its limit" outright would make that explicit, but it is not needed for the grade.

**4. Credit policy and late accounts: 3 (exceeds)**
- Earns it: "This summary does not decide whether Harbourline goes on hold; that decision belongs to Copperleaf's Finance Manager." This is the statement of what the summary leaves undecided that Round 1 asked for.
- The hold rule, reminder days, Finance Manager approval and the disputed-invoice rule (section 6.2, reminders stop for that invoice only) are all still correct against policy version 4.0.

**5. Plain and bank-ready: 2 (meets)**
- Earns it: the Sources line no longer names internal files, and it is now plain language. A bank reader can follow every line. There are no bootcamp or AI references, no bank details and no contact names, and the page fits one page.
- Loses the third grade: the policy section numbers (for example "section 2.1", "section 4.3") point to a policy the bank does not have, so they read as internal codes. The Sources line gives one general source line rather than a plain source line for each figure, which the third grade asks for.

### Pass rule

Passed. Every criterion is at 2 or better, and every figure still traces to figures.csv. No figure was changed in Round 2.

### Figure check (figures.csv)

No figures changed between Round 1 and Round 2. The new figure, 25,000, is the credit limit from customers.csv, and the 41 percent is 10,211.79 divided by 25,000. The Round 1 figure check stands.

### Open points for a Round 3, if you want a third grade on criterion 5

1. Drop the policy section numbers from the summary, or replace them with plain names such as "the hold rule in Copperleaf's credit policy".
2. Add a short plain source line to each table, for example "from Copperleaf's accounts receivable records as of 2 November 2026".

### Note for the author (not graded)

The Round 1 note about the Lantern Room (about 93 percent of its limit, not over it) is still open in the Round 1 section above and has not been changed here.
