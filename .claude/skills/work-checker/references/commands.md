# The code half: commands

Run from the root of the learner's folder (or of your sandbox copy), with the path to `scripts/check.py` wherever this skill is installed. Every command prints a Markdown report and, with `--save PATH`, saves it. Every report opens with **Exceptions to look into** and ends with **Files read** (size, line count and a short fingerprint of each file).

Files can be CSV, or Markdown with tables: `--table N` picks a document's Nth table (`inspect` lists them). Money is read to the cent: commas, £ $ € signs and (brackets) for negatives are handled. Filters: `--where "days_overdue>=7"`, `--where "age_band!=disputed"` (operators `>= <= != > < =`; text is compared without case). Repeat `--where` to combine filters.

| Command | What it answers | Main options |
| --- | --- | --- |
| `inspect FILE` | Which tables and columns a file has, which columns are numbers (with their totals), blanks, distinct values | none |
| `selftest` | Whether every command still catches planted mistakes in made-up files | none |
| `total FILE` | Rows, sums, duplicates, blanks, totals by group | `--sum COL` (repeatable), `--key COL` (duplicates), `--by COL` (groups), `--where`, `--table` |
| `compare FIRST SECOND` | Rows only in one, doubled, changed; totals and counts side by side | `--key COL` and `--key2 COL` (match on), `--value COL` / `--value2 COL` (compare and total), `--also COL` (compare another column), `--where` / `--where2`, `--table` / `--table2` |
| `ages FILE` | Days overdue and age bands worked out again from the due dates | `--asof YYYY-MM-DD` (default 2026-11-02, Copperleaf's statement date), `--due COL`, `--days COL`, `--band COL`, `--amount COL`, `--key COL` |
| `allocations MATCHES` | No payment used twice, used for more than it is, or applied to an unknown invoice; no invoice overpaid | `--payments FILE`, `--invoices FILE` (defaults: Copperleaf's week-44 payments and invoices), `--payment-col`, `--invoice-col`, `--applied-col` |
| `figures DOCUMENT` | Where each amount in a document comes from: a value, a column total, a group total, or several groups together | `--against FILE` (repeatable), `--also AMOUNT` (a figure checked earlier) |
| `stepcheck STEP-FOLDER` | Before a step is committed: missing files, empty parts of `NOTES.md` (route, hours, Check yourself scores, the three Reflection lines), log rows with no result, checker reports edited after saving | none |
| `files STEP-FOLDER` | Which files the step's *What you will make* list asks for, and which are missing | none |

## Examples (Copperleaf)

```text
python3 scripts/check.py selftest
python3 scripts/check.py inspect step-05-behind-the-screen/work/reminder-list-run-1.md
python3 scripts/check.py total step-05-behind-the-screen/start/figures.csv --sum amount_open --key invoice_no --by age_band --save step-05-behind-the-screen/work/checker-test.md
python3 scripts/check.py compare LIST.md figures.csv --key Invoice --key2 invoice_no --value "Amount open" --value2 amount_open --where2 "days_overdue>=7" --where2 "age_band!=disputed"
python3 scripts/check.py ages figures.csv --asof 2026-11-02 --days days_overdue --band age_band --amount amount_open
python3 scripts/check.py allocations payment-matches.csv --applied-col amount_applied
python3 scripts/check.py figures october-report.md --against figures.csv --also 36878.25
python3 scripts/check.py files step-09-month-end-setup
python3 scripts/check.py stepcheck step-05-behind-the-screen --save step-05-behind-the-screen/work/step-check.md
```

## Reading the results

- **An exception is a question, not an error.** "A2 is only in the first file" may mean the list is wrong, or the checked file is out of date, or the filter is wrong. Look before you say which.
- **`figures` "not found"** can be a figure worked from two files, a percentage, a rounded number or a made-up one. Look for where the document says it came from.
- **`compare` matches on the key you give.** If the keys are written differently (`INV-4141` and `4141`), every row shows as missing: check the key columns with `inspect` and say so.
- **`ages` bands** are not yet due, 1-30, 31-60, 61-90 and over 90; a row whose band column says disputed keeps its own line. If a policy uses other bands or stages, compare the stages with `compare --also` instead.
