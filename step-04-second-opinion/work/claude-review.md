# Second review: bank summary, as of 2 November 2026

**Verdict: not ready for Rosa to sign.** The invoice figures recompute correctly from figures.csv (totals, percentage, bands, counts, Harbourline's balance and oldest invoice).

**Not checked:** the credit policy and customers.csv were not provided, so no policy rule, section number or credit limit is verified. The one-page limit was not checked on a rendered layout.

## Fix or confirm before signing

### 1. Credit limit (line 23)
> "Its credit limit is 25,000, so the balance is about 41 percent of the limit."

25,000 is not in figures.csv. The 41% is right only if the limit is. The goal also contradicts itself: it allows "nothing else" beyond figures.csv and the policy, yet asks for the limit from customers.csv.
**Confidence:** sure it cannot be traced from the files provided; not saying it is wrong.

### 2. Hold timing (line 28)
> "At 60 days the account is put on hold (section 5.1)."

This clashes with line 29, which says "more than 60 days" and that a hold needs the Finance Manager's approval. A bank could read holds as automatic at day 60.
**Confidence:** very sure the lines conflict; unsure whether the policy itself words it this way.

### 3. Other accounts that may meet the hold rule (line 33)
> "Harbourline Hotels Group meets the hold test, because INV-4141 is 72 days past due."

Harbourline is the only account with an invoice over 60 days. The summary never says it is the only account meeting the rule, and nothing shows the other accounts were checked against the "10 percent over credit limit" test. The goal requires naming every such account.
**Confidence:** sure it is missing; cannot tell whether another account qualifies.

### 4. No currency (whole page, e.g. line 7)
> "**Total owed:** 36,878.25 across 40 open invoices."

A bank cannot tell what money this is. figures.csv does not say either, so confirm it rather than assume.
**Confidence:** very sure.

## Unclear

### 5. Age band definition (line 3)
> "**Age band** is the number of days an invoice is past its due date."

A band is a range of days, such as 31 to 60, not the number of days.
**Confidence:** sure.

### 6. Codes (lines 23 and 27 to 31)
> "INV-4141", "(section 2.1)", "(section 4.3)"

The goal bars codes a bank reader would need explained, and section numbers mean little without the policy.
**Confidence:** fairly unsure this fails; a judgement call.

## Minor or optional

### 7. Repetition (line 23)
> "all of them overdue" ... "All 10,211.79 of it is overdue."

The same fact appears twice.
**Confidence:** certain.

### 8. Disputed invoice (line 18)
> "Disputed (not banded) | 1,084.06 | 1"

The page does not say whose it is or how old. It is Brickyard Bistro, 33 days overdue. The goal does not require this, though a bank might ask.
**Confidence:** sure it is absent; low importance.

### 9. Sources (line 35)
> "**Sources:** Copperleaf Supply's accounts receivable records..."

One footer is enough to meet criterion 5, but "exceeds" asks for a source line for each figure.
**Confidence:** fairly sure.

## Also

Today is 16 December 2026. If the summary has not gone to the bank yet, check that a 2 November position is still what is wanted.

Attaching the credit policy (version 4.0) and customers.csv would settle points 1 to 3.
