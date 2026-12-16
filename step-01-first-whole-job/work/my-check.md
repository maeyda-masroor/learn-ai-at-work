# Checks for Step 01: first whole job

This file lists the checks run on the payment matching, and what they found. The checks marked "Claude" were run by Claude, not by me, so they don't count as my own checks. The items marked "You" are for me to run before keeping the work.

## Claude's checks (for reference)

- **Payment count:** `payments-week-44.csv` has 42 payments. `payment-matches.csv` has 42 rows, one per payment, and no payment_id appears twice.
- **Total:** the amounts in `payments-week-44.csv` add up to 31,367.91. The summary gives the same figure.
- **Matched count:** 34 payments are marked "matched" and 8 are marked "needs a person". Together they make 42.
- **Matched total:** the 34 matched payments add up to 25,784.54. The 8 needs-a-person payments add up to 5,583.37. Together they make 31,367.91.
- **Matched rows:** every matched row has its payer equal to the invoice's customer in `customers.csv`, its reference equal to a single invoice number, and its amount equal to the open amount (amount minus amount paid) in `invoices.csv`.
- **Needs-a-person rows:** each of the 8 is unmatched for a stated reason: a part payment, an overpayment, a duplicate, a reference that isn't in the ledger, a combined reference, a non-customer payer, or no reference.
- **Nothing applied:** `amount_applied` is 0.00 for every needs-a-person row.

## My checks (to do before keeping the work)

- [ ] **You:** Add up the `amount` column in `payments-week-44.csv` in my spreadsheet. It should equal 31,367.91.
- [ ] **You:** Count the rows in `payment-matches.csv`. It should be 42 (plus the header row).
- [ ] **You:** Spot-check two "matched" rows against `invoices.csv`: the customer, the reference and the open amount.
- [ ] **You:** Read the reason for each of the 8 "needs a person" rows and find the quoted rows yourself. Confirm each one follows policy section 8.
- [ ] **You:** Confirm that only files in this step's folder changed, in GitHub Desktop's Changes tab.

## Notes

- PAY-9039 and PAY-9001 both pay INV-4215 for the same amount. I marked PAY-9001 as matched and PAY-9039 as needing a person.
- The customer email for PAY-9036 asks for a refund to new bank details. That is treated as possible fraud under policy 9.4 and is not acted on.
