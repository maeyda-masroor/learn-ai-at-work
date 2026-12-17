# Step 07 test and approval: month-end receivables setup

Prepared by Claude for the Step 07 month-end setup, run date Monday 2 November 2026. This record is not an approval. Rosa's approval in section 3 is still pending.

## 1) Test by Results

**Run 1** is the report run with the four Rosa rows in `corrections.csv` (PAY-9035, PAY-9036 and both PAY-9038 rows), before the PAY-9037 row was added. Its figures were compared with the checked `step-02-three-deliverables/work/claude/figures.csv`, counted by age band.

An earlier run without Rosa's rows gave a total open of 40,048.40. The 3,170.15 difference is exactly the three payments Rosa decided on in `step-02-three-deliverables/start/rosas-decisions.md`, which the first run held back. That is why the corrections file records them.

| Band | Step 02 figures.csv (invoices, amount) | Run 1 (invoices, amount) | Match |
|---|---|---|---|
| Not yet due | 24, 18,028.55 | 24, 18,028.55 | Yes |
| 1 to 30 days | 11, 12,441.91 | 11, 12,441.91 | Yes |
| 31 to 60 days | 3, 3,908.97 | 3, 3,908.97 | Yes |
| 61 to 90 days | 1, 1,414.76 | 1, 1,414.76 | Yes |
| Over 90 days | 0, 0.00 | 0, 0.00 | Yes |
| Disputed (outside the bands) | 1, 1,084.06 | 1, 1,084.06 | Yes |
| **Total open** | 40, 36,878.25 | 40, 36,878.25 | Yes |

The step 02 bands were totalled from the file separately, without the report script, and they agree with the table.

**Policy 4.1 holds.** The hold rule was checked separately, without the report script, against the same inputs:
- Any invoice more than 60 days overdue: INV-4141 (Harbourline Hotels Group, C001) is 72 days overdue. Harbourline is on the hold list in Run 1. This matches.
- Balance more than 10 percent over the credit limit: no customer meets this. The highest ratio is The Lantern Room at 92.6 percent of its limit, below the 110 percent trigger, so it is not on hold. This matches the report.

**Changes made while testing.** Three problems were found and fixed before Run 1:
- `build_report.py` looked for the `copperleaf/` folder one level too high, so it could not run. The path was corrected.
- Correction rule 2 could not record a part payment or a split payment, so it was extended. A correction row now carries the amount applied to its invoice.
- A note in `corrections.csv` had an unquoted comma, which broke the file's columns. The commas were removed from the notes.

## 2) Correction Re-Run (PAY-9037 → INV-4220)

The correction row added: `PAY-9037, INV-4220, 495.46, Ben, 2026-11-02, Confirmed by Ben by phone with the customer`. The row passes rule 2: the amount equals the payment and INV-4220's open balance, and the row has a name and a date.

| Figure | Before (Run 1) | After (with PAY-9037 row) | Change |
|---|---|---|---|
| Total open | 36,878.25 (40 invoices) | 36,382.79 (39 invoices) | −495.46 |
| 1 to 30 days band | 12,441.91 (11 invoices) | 11,946.45 (10 invoices) | −495.46 |
| Unallocated payments | 2,413.22 (includes PAY-9037, 495.46) | 1,917.76 (PAY-9037 removed) | −495.46 |
| INV-4220 | Open, 495.46 | Settled | Removed from the open list |
| Not yet due | 18,028.55 | 18,028.55 | None |
| 31 to 60 and 61 to 90 days | 3,908.97 and 1,414.76 | unchanged | None |
| Disputed (INV-4199) | 1,084.06 | 1,084.06 | None |

Only the changes in the table moved. The 495.46 drops out of the 1 to 30 days band and out of total open, and the unallocated total falls by the same amount. The after figures match the Step 07 README's expected values.

## 3) Rosa's Approval

**Date of this record:** Thursday 17 December 2026

**Files covered by this approval:**

| File | What it is |
|---|---|
| `step-07-month-end-setup/work/month-end/instructions.md` | Standing instructions for the month-end receivables report |
| `step-07-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md` | The skill's steps for running the report |
| `step-07-month-end-setup/work/month-end/build_report.py` | The script that writes the report |
| `step-07-month-end-setup/work/month-end/corrections.csv` | Confirmed corrections, read by every run |

**Approval:** Not yet given. Rosa, Finance Manager, to complete the lines below after reading sections 1 and 2.

- [ ] Approved as tested, for the files listed above
- [ ] Approved with changes (describe below)
- [ ] Not approved (describe below)

Rosa's name: ____________________

Date: ____________________

Comments: ____________________
