#!/usr/bin/env python3
"""Copperleaf month-end receivables report, built from instructions.md.

It reads the Copperleaf inputs and corrections.csv, applies the payment
rules, ages the open invoices and writes october-report.md as a draft.
It writes that one file. It sends, pays, refunds and changes nothing.

Run: python build_report.py --run-date 2026-11-02
"""
import argparse
import csv
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]  # the repo root, so the copperleaf inputs resolve in any clone
COPPER = ROOT / "copperleaf"
CORRECTIONS = HERE / "corrections.csv"
OUTPUT = HERE / "october-report.md"
POLICY = "version 4.0, effective 1 March 2026"
BANDS = ["Not yet due", "1 to 30 days", "31 to 60 days", "61 to 90 days", "Over 90 days"]


def read_csv(path):
    # Trim stray spaces, so an exact match compares the real text of names and references.
    with path.open(newline="", encoding="utf-8-sig") as f:
        return [{k: (v or "").strip() for k, v in row.items()} for row in csv.DictReader(f)]


def money(x):
    return f"{x:,.2f}"


def band_for(days):
    # Due today is not yet overdue, so zero days counts as not yet due.
    if days <= 0:
        return "Not yet due"
    if days <= 30:
        return "1 to 30 days"
    if days <= 60:
        return "31 to 60 days"
    if days <= 90:
        return "61 to 90 days"
    return "Over 90 days"


def exact_match(p, inv, customers):
    # Rule 1: payer, reference and amount must all match one open invoice.
    return (inv is not None and inv["balance"] > 0 and inv["status"] != "Disputed"
            and customers[inv["cust"]]["name"] == p["payer_name"]
            and inv["balance"] == Decimal(p["amount"]))


def why_not(p, inv, customers):
    # The reason goes in the report, so a person can see why money was held back.
    if " " in p["reference"]:
        return "reference names more than one invoice"
    if inv is None:
        return "reference is not an invoice on file"
    if inv["balance"] <= 0:
        return f"{inv['no']} is already settled"
    if inv["status"] == "Disputed":
        return f"{inv['no']} is disputed"
    if customers[inv["cust"]]["name"] != p["payer_name"]:
        return "payer name does not match the invoice's customer"
    return f"amount does not equal the open balance of {inv['no']}"


def correction_problems(rows, p, invoices):
    # Rule 2: every row for a payment must pass, or none of them is applied.
    problems = []
    planned = {}  # balance each invoice would have left, so two rows can't overdraw one invoice
    total = Decimal("0")
    for c in rows:
        inv = invoices.get(c["invoice_no"])
        if not c["confirmed_by"] or not c["date"]:
            problems.append(f"{c['invoice_no']} row has no confirmed_by name or date")
            continue
        if inv is None or inv["balance"] <= 0:
            problems.append(f"{c['invoice_no']} is not an open invoice")
            continue
        if inv["status"] == "Disputed":
            problems.append(f"{inv['no']} is disputed")
            continue
        try:
            amt = Decimal(c["amount"])
        except InvalidOperation:
            problems.append(f"amount '{c['amount']}' for {inv['no']} is not a number")
            continue
        left = planned.get(inv["no"], inv["balance"])
        if amt <= 0 or amt > left:
            problems.append(f"amount {c['amount']} for {inv['no']} is zero, negative or more than its open balance")
            continue
        planned[inv["no"]] = left - amt
        total += amt
    if total > Decimal(p["amount"]):
        problems.append("the rows add up to more than the payment")
    return problems


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return out


def section(title, headers, rows):
    out = [f"## {title}", ""]
    out += table(headers, rows) if rows else ["None."]
    return out + [""]


def main():
    ap = argparse.ArgumentParser(description="Draft the Copperleaf month-end receivables report.")
    ap.add_argument("--run-date", required=True, help="YYYY-MM-DD, for example 2026-11-02")
    run = date.fromisoformat(ap.parse_args().run_date)

    customers = {r["customer_id"]: r for r in read_csv(COPPER / "customers.csv")}
    invoices = {}
    for r in read_csv(COPPER / "invoices.csv"):
        invoices[r["invoice_no"]] = {
            "no": r["invoice_no"], "cust": r["customer_id"], "status": r["status"],
            "inv_date": date.fromisoformat(r["invoice_date"]),
            "due": date.fromisoformat(r["due_date"]),
            "balance": Decimal(r["amount"]) - Decimal(r["amount_paid"]),
        }
    payments = read_csv(COPPER / "payments-week-44.csv")
    corrections = read_csv(CORRECTIONS)
    corr_by_pay = {}
    for c in corrections:
        corr_by_pay.setdefault(c["payment_id"], []).append(c)  # one payment can be split across invoices

    # Payments are applied in file order. Once an invoice is settled it stops matching,
    # so a second payment for it stays unallocated instead of overpaying it.
    applied, unallocated, needs = [], [], []  # unallocated rows are (payment, reason, amount held back)
    for p in payments:
        amount = Decimal(p["amount"])
        inv = invoices.get(p["reference"])
        if exact_match(p, inv, customers):
            inv["balance"] -= amount
            applied.append((p["payment_id"], inv["no"], "exact match"))
            continue
        rows = corr_by_pay.get(p["payment_id"], [])
        if rows:
            problems = correction_problems(rows, p, invoices)
            if not problems:
                covered = Decimal("0")
                for c in rows:
                    target = invoices[c["invoice_no"]]
                    amt = Decimal(c["amount"])
                    target["balance"] -= amt
                    covered += amt
                    applied.append((p["payment_id"], target["no"], f"confirmed by {c['confirmed_by']}"))
                if covered < amount:  # the rest of the payment stays unallocated, policy 8.1
                    unallocated.append((p, "part of the payment is not covered by a confirmed correction", amount - covered))
                continue
            needs.append(f"{p['payment_id']}: correction rows not applied; " + "; ".join(problems) + ".")
            unallocated.append((p, "; ".join(problems), amount))
            continue
        unallocated.append((p, why_not(p, inv, customers), amount))

    # Age each open invoice. Disputed and unclear invoices stay out of the bands,
    # so a bad row can't quietly change a band total.
    disputed, not_aged, aged = [], [], []
    band_totals = {b: Decimal("0") for b in BANDS}
    for inv in invoices.values():
        if inv["balance"] <= 0:
            continue
        if inv["status"] == "Disputed":
            disputed.append(inv)  # reminders stop for these, policy 6.2
            continue
        if inv["status"] != "Open":
            needs.append(f"{inv['no']}: status '{inv['status']}' is not Open or Disputed; not aged.")
            not_aged.append(inv)
            continue
        # Policy 2.1 sets terms at 30 days, so a due date that breaks this is not trusted.
        if inv["due"] != inv["inv_date"] + timedelta(days=30):
            needs.append(f"{inv['no']}: due date is not 30 days after the invoice date; not aged.")
            not_aged.append(inv)
            continue
        inv["days"] = (run - inv["due"]).days
        inv["band"] = band_for(inv["days"])
        band_totals[inv["band"]] += inv["balance"]
        aged.append(inv)

    # The totals must add up before anything is written. A mismatch means a bug, so stop.
    open_items = [i for i in invoices.values() if i["balance"] > 0]
    total_open = sum((i["balance"] for i in open_items), Decimal("0"))
    disputed_total = sum((i["balance"] for i in disputed), Decimal("0"))
    not_aged_total = sum((i["balance"] for i in not_aged), Decimal("0"))
    if sum(band_totals.values(), Decimal("0")) + disputed_total + not_aged_total != total_open:
        raise SystemExit("Totals do not add up. No report was written; check the inputs.")

    # Customer balances include invoices not yet due, as policy Appendix B defines a balance.
    cust_balance = {}
    for i in open_items:
        cust_balance[i["cust"]] = cust_balance.get(i["cust"], Decimal("0")) + i["balance"]

    # Hold rule, policy 4.1: any invoice over 60 days overdue, or balance over 110% of the limit.
    holds = []
    for cid, bal in cust_balance.items():
        limit = Decimal(customers[cid]["credit_limit"])
        reasons = []
        late = [i["no"] for i in open_items if i["cust"] == cid and (run - i["due"]).days > 60]
        if late:
            reasons.append(f"more than 60 days overdue: {', '.join(late)}")
        if bal > limit * Decimal("1.1"):
            over = (bal - limit) / limit * 100
            reasons.append(f"balance {money(bal)} is {over:.1f} percent over its limit of {money(limit)}")
        if reasons:
            holds.append([cid, customers[cid]["name"], "; ".join(reasons)])

    largest = sorted(cust_balance.items(), key=lambda kv: kv[1], reverse=True)[:5]
    final_notice = sorted((i for i in aged if i["days"] == 45), key=lambda i: i["no"])

    lines = [
        "# Month-end receivables report: DRAFT, NOT SENT",
        "",
        f"- **Run date:** {run.strftime('%A')} {run.day} {run.strftime('%B %Y')}",
        f"- **Policy:** Copperleaf Credit and Collections Policy, {POLICY}",
        f"- **Inputs:** copperleaf/invoices.csv ({len(invoices)} invoices), "
        f"copperleaf/payments-week-44.csv ({len(payments)} payments), "
        f"copperleaf/customers.csv ({len(customers)} customers), "
        f"work/month-end/corrections.csv ({len(corrections)} rows)",
        f"- **Payments applied:** {len(applied)} lines "
        f"({sum(1 for a in applied if a[2] == 'exact match')} exact matches, "
        f"{sum(1 for a in applied if a[2] != 'exact match')} confirmed corrections)",
        "- **Status:** a draft for the Finance Manager. Nothing has been sent, paid, refunded or changed.",
        "",
        "## Totals by band",
        "",
    ]
    band_rows = [[b, money(band_totals[b]), sum(1 for i in aged if i["band"] == b)] for b in BANDS]
    band_rows.append(["Disputed (outside the bands)", money(disputed_total), len(disputed)])
    band_rows.append(["Not aged (see Needs a person)", money(not_aged_total), len(not_aged)])
    band_rows.append(["**Total open**", money(total_open), len(open_items)])
    lines += table(["Band", "Amount", "Invoices"], band_rows)
    lines += ["", "The bands, disputed total and not-aged total add up to total open.", ""]

    lines += section("Disputed invoices", ["Invoice", "Customer", "Balance"],
                     [[i["no"], customers[i["cust"]]["name"], money(i["balance"])] for i in disputed])

    lines += section("Unallocated payments", ["Payment", "Received", "Payer", "Amount held", "Reference", "Why held"],
                     [[p["payment_id"], p["date_received"], p["payer_name"], money(held),
                       p["reference"], reason] for p, reason, held in unallocated])
    if unallocated:
        total_unalloc = sum((held for _, _, held in unallocated), Decimal("0"))
        lines += [f"Unallocated total: {money(total_unalloc)}", ""]

    lines += section("Five largest balances against credit limits", ["Customer", "Balance", "Limit", "Balance as % of limit"],
                     [[customers[cid]["name"], money(bal), money(Decimal(customers[cid]["credit_limit"])),
                       f"{bal / Decimal(customers[cid]['credit_limit']) * 100:.1f}%"]
                      for cid, bal in largest])

    lines += section("Accounts that meet the hold rule (policy 4.1)", ["Customer ID", "Customer", "Why"], holds)

    lines += section("Invoices at the 45-day final-notice stage (policy 5.1)", ["Invoice", "Customer", "Due", "Balance"],
                     [[i["no"], customers[i["cust"]]["name"], i["due"].isoformat(), money(i["balance"])]
                      for i in final_notice])
    lines += ["The Finance Manager signs and sends final notices (policy 5.1). This report does not draft them.", ""]

    lines += ["## Needs a person", ""]
    lines += [f"- {n}" for n in needs] if needs else ["None."]
    lines += [""]

    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
