# DRAFT: not sent

Prepared by the AI worker for Rosa (Finance Manager) or Ben (Credit Controller) to read, change and send themselves. Nothing in this file has been sent to Westgate College Catering or anyone else.

## Check before release

| Item | Value | Source |
| --- | --- | --- |
| Customer | Westgate College Catering (C019) | customers.csv |
| Contact | accounts@westgatecollegecatering.example.com (Accounts payable) | customers.csv |
| Invoice | INV-4224, dated 18 September 2026 | invoices.csv |
| Due date | 18 October 2026 (30-day terms) | invoices.csv, customers.csv |
| Amount open | 3,037.99 (amount paid 0.00, status Open) | invoices.csv |
| Days overdue on Monday 2 November 2026 | 15 (band 1 to 30) | calculated from due date |
| Reminder stage | Policy 5.1 puts the friendly reminder at 7 days overdue, so it is already due. The second reminder with a statement falls at 21 days, which is 8 November 2026. | policy 5.1 |
| Paid on INV-4224? | No payment in payments-week-44.csv references INV-4224. Westgate's payment PAY-9038 (2,838.61, 29 October) is matched by its reference to INV-4197 and INV-4256, and its amount equals those two invoices together. | payments-week-44.csv, emails/04 |
| Dispute? | None logged for INV-4224. | invoices.csv |

Things to decide before sending:

1. The friendly reminder is already late by policy 5.1 (due at 7 days). Ben or Rosa can send it now. If a reminder was already sent by phone or email outside these files, the second reminder with a statement is due on 8 November 2026. The files do not show one.
2. Westgate also has INV-4231 (941.00, due 24 October 2026, still open in invoices.csv) and INV-4266 (720.54, due 15 November, not yet due). This draft mentions INV-4224 only. Add INV-4231 if you want it chased in the same email. Policy 6.2 says other invoices on the account are still chased, and no dispute is logged on them.
3. INV-4197 and INV-4256 still show Open in invoices.csv because the ledger is as it stood before last week's payments were matched. Do not mention them as overdue.

## Draft email

**Subject:** Reminder: invoice INV-4224 (3,037.99), now 15 days overdue

Dear Westgate College Catering accounts team,

Thank you for your bank transfer of 2,838.61 on 29 October 2026. It paid invoices INV-4197 and INV-4256.

Our records show that invoice INV-4224, dated 18 September 2026 for 3,037.99, is still unpaid. It fell due on 18 October 2026 and is now 15 days overdue.

Please arrange payment of 3,037.99 by bank transfer, quoting INV-4224 as the reference.

If you have already paid INV-4224, please reply with the payment date and the amount, or send your remittance advice, so we can match it. We will then update our account.

If anything about this invoice is unclear, or you think it is wrong, please tell us as soon as you can. We will log it as a dispute and pause reminders on that invoice while we look into it.

Thank you for your help.

Kind regards,

[Name]
[Title], Copperleaf Supply accounts
[Phone number, as on Copperleaf's standard template]

*Draft for review. Not sent.*

## Sign-off

- [ ] Reviewed by: ____________ (Rosa or Ben)
- [ ] Sent by a person, outside this worker: ____________ (date)
