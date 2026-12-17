# DRAFT: Second reminder, Pocket Espresso Bar (C009)

Status: draft for Ben (Credit Controller) to review. NOT SENT. A person reads and sends every customer message (policy 5.3).

To: accounts@pocketespressobar.example.com
Subject: Second reminder and statement of account: overdue invoices INV-4196 and INV-4206

Dear Accounts team,

This is a second reminder about two invoices on your account that are now overdue. A friendly reminder was sent on [FIRST REMINDER DATE - Ben to confirm]. We have not yet received payment or a reply.

Statement of account (open invoices, customer C009):

| Invoice | Invoice date | Due date | Amount outstanding |
| --- | --- | --- | --- |
| INV-4196 | 27 Aug 2026 | 26 Sep 2026 | 210.07 |
| INV-4206 | 4 Sep 2026 | 4 Oct 2026 | 129.15 |
| **Total due** | | | **339.22** |

Please arrange payment of 339.22 by [NEW PAYMENT DATE - Ben to set]. If a payment has already been made, please send us the remittance details so we can match it. If you dispute any of these invoices, please tell us which one and why by the same date, so we can look into it.

If you would like to discuss a payment arrangement, please reply to this email and I will be glad to talk it through.

Kind regards,

Ben
Credit Controller, Copperleaf Supply

---

Notes for Ben (not part of the email):
- Figures come from copperleaf/invoices.csv (open invoices for C009). No payment from C009 appears in payments-week-44.csv. Check the ledger again before sending (policy 5.2).
- Before sending, confirm neither invoice is paid, credited or disputed. Policy 5.2 forbids reminders for those.
- The first reminder date is not in copperleaf/emails/, so please add it.
- Timing: policy 5.1 sets the second reminder at 21 days after the due date. INV-4196 reached 21 days on 17 Oct 2026. INV-4206 reached 21 days on 25 Oct 2026. Both invoices are past 60 days overdue as of 17 Dec 2026 (section 4.1 hold trigger), so check with Rosa whether a hold should be proposed rather than sending only another reminder.
