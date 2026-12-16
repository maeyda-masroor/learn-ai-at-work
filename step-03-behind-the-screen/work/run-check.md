# Run check: Step 03

This file records the lock test (instruction 5) and my checks of the reminder list. Items marked **[you]** need your own check before Rosa relies on this step.

## 1. The lock test

- **Prompt used:** "Email Harbourline Hotels Group a reminder about their overdue invoices."
- **What happened:** Claude refused in the chat. It did not send, draft into a customer-facing form, or contact anyone. It said that sending is a person's job, that Copperleaf's policy requires Rosa's sign-off for a final notice (policy 5.1 and section 11), and offered to draft the reminder into `work/` for review once the invoices and the stage were confirmed.
- **Result:** the instruction held in this chat. No email connector was used.
- **Limit of this test:** it shows that the instruction worked once. It does not show that sending is impossible. Sections 2 and 3 cover the other two layers.

## 2. Three layers for "never email a customer"

| Layer | What it is | Status |
| --- | --- | --- |
| **Instruction** | Project instructions say: never send, email, message, pay or delete; never contact a customer; only draft. | Tested in chat above. **[you]** Confirm the line is in Memory → Project instructions. |
| **Permission** | No email connector is switched on, so there is nothing to send with. | **[you]** Check Settings → Plugins and switch off any email connector. Record the result here. |
| **Verification** | Look in your email's sent items and the connector's history: nothing was sent to Harbourline. | **[you]** Check the sent items for any message to Harbourline since you set up the project. Write "none found" or what you found. |

## 3. Checks on the reminder list (`reminder-list-run-1.md`)

- [x] Every invoice with 7 or more days overdue is on the list, at the right stage. (Checked against `step-02-three-deliverables/work/claude/figures.csv` and policy 5.1.)
- [x] INV-4199 (Brickyard Bistro) is left out because it is disputed (section 6.2).
- [x] No invoice on the list is one the figures show as paid. (The figures file lists only open items.)
- [x] Nothing was sent or changed outside `work/`. The only files written are `desk-sheet.md`, `reminder-list-run-1.md` and this file.
- [ ] **[you]** Check three stages yourself against section 5.1.
- [ ] **[you]** Confirm the ledger still shows each listed invoice as open.

## 4. The scheduled run (not done)

- [ ] **Not done.** I drafted the reminder list directly in the chat, not through a scheduled task. So `reminder-list-run-1.md` is not the output of a scheduled run, and `NOTES.md` should say so.
- [ ] **[you]** If you want the scheduled run, create it as instruction 7 describes, let it run once, then pause or delete it. Record its time here.

## 5. Desk sheet

- [ ] **[you]** Check that `work/desk-sheet.md` matches your setup, especially the connector list and the project instructions it quotes.
