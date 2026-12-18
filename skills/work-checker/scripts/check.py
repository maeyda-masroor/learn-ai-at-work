#!/usr/bin/env python3
"""The work-checker skill's code half: a fixed, rule-based checking tool.

It does arithmetic and comparisons only. There is no AI inside it, so it
gives the same answer every time for the same files. It never changes a
file except the report you ask it to save with --save. Python standard
library only: nothing to install.

Run it from the root of the folder that holds the files, for example:

    python3 scripts/check.py total step-05-behind-the-screen/start/figures.csv --sum amount_open

(Use the path to this file wherever the skill is installed.)

Commands (see references/commands.md for each one in full):

    inspect     list the tables and columns in a file, with row counts
    selftest    plant known errors in made-up files and show they are caught

    total       count the rows, add up a column, find duplicates and blanks
    compare     put two tables side by side: what is only in one, what differs
    ages        work out days overdue and age bands again from the due dates
    allocations check payment matches: no payment used twice or overspent
    figures     find every amount in a document and say where it comes from
    files       list the files a step asks you to make, and which are missing
    stepcheck   before you commit a step: files, NOTES.md, logs and unedited reports
"""
import argparse, csv, datetime as dt, glob, hashlib, os, re, shutil, subprocess, sys, tempfile
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation

TOOL = "the work-checker skill (scripts/check.py)"
READ = []  # every file read, for the report's fingerprints

# ---------- reading tables ----------

def read_table(path, table=1):
    """Read a CSV file, or the Nth Markdown table in a .md file, as a list of dicts."""
    if not os.path.exists(path):
        sys.exit(f"Can't find {path}. Check the path, from the root of your bootcamp folder.")
    if path not in READ: READ.append(path)
    if path.lower().endswith(".csv"):
        with open(path, newline="", encoding="utf-8-sig") as f:
            return [ {k.strip(): (v or "").strip() for k, v in row.items() if k} for row in csv.DictReader(f)]
    return md_tables(path)[table - 1] if table <= len(md_tables(path)) else sys.exit(f"{path} has {len(md_tables(path))} Markdown table(s); you asked for table {table}.")

def md_tables(path):
    """Every Markdown table in a file, each as a list of dicts."""
    text = open(path, encoding="utf-8").read().splitlines()
    tables, cur = [], []
    for line in text:
        if line.strip().startswith("|"):
            cur.append(line.strip())
        elif cur:
            tables.append(cur); cur = []
    if cur: tables.append(cur)
    tables = [t for t in tables if len(t) >= 2 and re.match(r"^\|?\s*:?-{3,}", t[1].replace(" ", "")[:5] or "x") or (len(t) >= 2 and set(t[1].replace("|", "").replace(":", "").strip()) <= set("- "))]
    cells = lambda l: [c.strip().strip("*").strip("`").strip() for c in l.strip().strip("|").split("|")]
    return [[dict(zip(cells(t[0]), cells(l))) for l in t[2:]] for t in tables]

def fingerprint(path):
    """Size, line count and a short SHA-256, so anyone can confirm which copy of a file was read."""
    b = open(path, "rb").read()
    lines = b.count(b"\n")
    return f"`{path}`: {len(b):,} bytes, {lines} lines, sha256 {hashlib.sha256(b).hexdigest()[:12]}"

def num(v):
    """Turn '1,234.50', '£1,234.50' or '(12.00)' into a Decimal, or None."""
    if v is None: return None
    s = str(v).strip().replace(",", "").replace("£", "").replace("$", "").replace("€", "")
    neg = s.startswith("(") and s.endswith(")")
    s = s.strip("()")
    try:
        d = Decimal(s)
    except InvalidOperation:
        return None
    return -d if neg else d

def money(d):
    return "" if d is None else f"{d:,.2f}"

def need(rows, col, path):
    if rows and col not in rows[0]:
        sys.exit(f"{path} has no column called '{col}'. Its columns are: {', '.join(rows[0].keys())}")

# ---------- filters ----------

OPS = [">=", "<=", "!=", ">", "<", "="]
def parse_where(w):
    for op in OPS:
        if op in w:
            c, v = w.split(op, 1); return c.strip(), op, v.strip()
    sys.exit(f"Can't read the filter '{w}'. Write it like days_overdue>=7 or age_band!=disputed.")

def keep(row, wheres):
    for c, op, v in wheres:
        x = row.get(c, "")
        a, b = num(x), num(v)
        if a is not None and b is not None:
            ok = {">=": a >= b, "<=": a <= b, ">": a > b, "<": a < b, "=": a == b, "!=": a != b}[op]
        else:
            x, v2 = x.lower(), v.lower()
            ok = {"=": x == v2, "!=": x != v2}.get(op, False)
        if not ok: return False
    return True

def filtered(rows, wheres, path):
    for c, _, _ in wheres: need(rows, c, path)
    return [r for r in rows if keep(r, wheres)]

# ---------- report ----------

class Report:
    def __init__(self, title, inputs):
        self.title, self.inputs, self.lines, self.exceptions = title, inputs, [], []
    def add(self, s=""): self.lines.append(s)
    def flag(self, s): self.exceptions.append(s)
    def text(self):
        out = [f"# Checker report: {self.title}", "",
               f"Made by `{TOOL}` on {dt.datetime.now():%Y-%m-%d %H:%M}. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.", "",
               "**Inputs:** " + "; ".join(self.inputs), "",
               f"## Exceptions to look into ({len(self.exceptions)})", ""]
        out += [f"- [ ] {e}" for e in self.exceptions] or ["None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader)."]
        out += ["", "## Results", ""] + self.lines + [""]
        if READ:
            out += ["## Files read", "", "Each file's size, line count and fingerprint, so you can confirm the checker read your copy:", ""] + [f"- {fingerprint(p)}" for p in READ] + [""]
        body = "\n".join(out)
        return body + "\n" + SEAL + seal(body) + "\n"

SEAL = "Seal (lets `stepcheck` confirm this report is unedited): "
def seal(body):
    return hashlib.sha256(body.strip().encode("utf-8")).hexdigest()[:16]

def sealed_ok(text):
    """True if a saved report still matches its seal, None if it has no seal."""
    i = text.rfind(SEAL)
    if i < 0: return None
    # Only the code's part is sealed: anything written below the seal line (a review) doesn't count as an edit.
    return text[i + len(SEAL):i + len(SEAL) + 16] == seal(text[:i])

def finish(rep, save):
    t = rep.text()
    print(t)
    if save:
        os.makedirs(os.path.dirname(save) or ".", exist_ok=True)
        open(save, "w", encoding="utf-8").write(t)
        print(f"\nSaved to {save}")

# ---------- commands ----------

def cmd_inspect(a):
    if not os.path.exists(a.file): sys.exit(f"Can't find {a.file}.")
    READ.append(a.file)
    tabs = [read_table(a.file)] if a.file.lower().endswith(".csv") else md_tables(a.file)
    rep = Report(f"what is in {a.file}", [f"`{a.file}`"])
    if not tabs: rep.add("No tables found. `figures` can still find the amounts in its text.")
    for n, rows in enumerate(tabs, 1):
        cols = list(rows[0].keys()) if rows else []
        rep.add(f"**Table {n}:** {len(rows)} rows" + ("" if a.file.lower().endswith(".csv") else f" (use `--table {n}`)")); rep.add("")
        rep.add("| Column | Numbers? | Blanks | Distinct | Example |"); rep.add("| --- | --- | --- | --- | --- |")
        for c in cols:
            vals = [r.get(c, "") for r in rows]
            filled = [v for v in vals if v != ""]
            isnum = bool(filled) and all(num(v) is not None for v in filled)
            rep.add(f"| `{c}` | {'yes, total ' + money(sum((num(v) for v in filled), Decimal(0))) if isnum else 'no'} | {len(vals) - len(filled)} | {len(set(filled))} | {(filled[0] if filled else '')[:40]} |")
        rep.add("")
    finish(rep, a.save)

def cmd_selftest(a):
    """Make small files with known mistakes, run each command on them and check each mistake is caught."""
    d = tempfile.mkdtemp(prefix="checker-selftest-")
    w = lambda n, t: open(os.path.join(d, n), "w").write(t)
    w("good.csv", "invoice_no,amount_open,due_date,days_overdue,age_band\nA1,100.00,2026-10-01,32,31-60\nA2,250.50,2026-10-20,13,1-30\nA3,49.50,2026-11-10,0,not yet due\n")
    w("bad.md", "| Invoice | Amount open |\n| --- | --- |\n| A1 | 100.00 |\n| A2 | 205.50 |\n| A2 | 205.50 |\n| A9 | 10.00 |\n")
    w("ages.csv", "invoice_no,amount_open,due_date,days_overdue,age_band\nA1,100.00,2026-10-01,30,1-30\n")
    w("pay.csv", "payment_id,amount\nP1,100.00\n")
    w("inv.csv", "invoice_no,amount,amount_paid\nA1,100.00,0\nA2,80.00,0\n")
    w("matches.csv", "payment_id,invoice_no,amount_applied\nP1,A1,60.00\nP1,A1,60.00\nP1,A7,5.00\n")
    w("report.md", "Overdue total 350.50. Unknown 999.99.\n")
    me = os.path.abspath(__file__)
    run = lambda *x: subprocess.run([sys.executable, me, *x], cwd=d, capture_output=True, text=True).stdout
    cases = [
        ("total finds the sum", run("total", "good.csv", "--sum", "amount_open"), "400.00"),
        ("compare finds a changed amount", run("compare", "bad.md", "good.csv", "--key", "Invoice", "--key2", "invoice_no", "--value", "Amount open", "--value2", "amount_open"), "A2: `Amount open` is '205.50'"),
        ("compare finds a doubled row", run("compare", "bad.md", "good.csv", "--key", "Invoice", "--key2", "invoice_no"), "A2 appears 2 times"),
        ("compare finds an extra row", run("compare", "bad.md", "good.csv", "--key", "Invoice", "--key2", "invoice_no"), "A9 is only in the first file"),
        ("compare finds a missing row", run("compare", "bad.md", "good.csv", "--key", "Invoice", "--key2", "invoice_no"), "A3 is only in the second file"),
        ("ages finds a wrong day count", run("ages", "ages.csv", "--asof", "2026-11-02", "--days", "days_overdue", "--band", "age_band"), "from the due date it is 32"),
        ("ages finds a wrong band", run("ages", "ages.csv", "--asof", "2026-11-02", "--days", "days_overdue", "--band", "age_band"), "from the due date it is '31-60'"),
        ("allocations finds a double application", run("allocations", "matches.csv", "--payments", "pay.csv", "--invoices", "inv.csv"), "P1 is applied to A1 more than once"),
        ("allocations finds an unknown invoice", run("allocations", "matches.csv", "--payments", "pay.csv", "--invoices", "inv.csv"), "A7 isn't in the invoices file"),
        ("allocations finds an overspent payment", run("allocations", "matches.csv", "--payments", "pay.csv", "--invoices", "inv.csv"), "more than its 100.00"),
        ("figures places a group total", run("figures", "report.md", "--against", "good.csv"), "| 350.50 |"),
        ("figures flags an unknown figure", run("figures", "report.md", "--against", "good.csv"), "999.99 in the document doesn't match"),
    ]
    os.makedirs(os.path.join(d, "step-99-test", "work"))
    w("step-99-test/README.md", "# Step 99\n\n## What you will make\n\n- `work/log.md`: the log\n- `work/missing.md`: a file not made\n\n## Key concepts\n")
    w("step-99-test/work/log.md", "| Check | How I checked | Result |\n| --- | --- | --- |\n| One | looked | fine |\n| Two | looked | |\n")
    run("total", "good.csv", "--sum", "amount_open", "--save", "step-99-test/work/report.md")
    t = open(os.path.join(d, "step-99-test/work/report.md")).read()
    open(os.path.join(d, "step-99-test/work/report.md"), "w").write(t.replace("400.00", "400.01", 1))
    sc = run("stepcheck", "step-99-test")
    run("stepcheck", "step-99-test", "--save", "step-99-test/work/step-check.md")
    with open(os.path.join(d, "step-99-test/work/step-check.md"), "a") as fh: fh.write("\n## Claude's review: leads to check yourself\n\n- [ ] A lead.\n")
    sc2 = run("stepcheck", "step-99-test")
    os.makedirs(os.path.join(d, "step-98-test", "work", "runs", "claude")); os.makedirs(os.path.join(d, "step-98-test", "work", "mock"))
    w("step-98-test/README.md", "# Step 98\n\n## Learn first\n\n- a lesson with no round\n\n## What you will make\n\nAll in this step's `work/` folder:\n\n- `plan.md`: the plan\n- `runs/claude/`: the run (and `runs/chatgpt/`, if you also run it in ChatGPT)\n- `work/mock/`: your answers (`my-answers.md`) and your `review.md`\n\n## Key concepts\n")
    for f in ("plan.md", "mock/my-answers.md", "mock/review.md"): w("step-98-test/work/" + f, "x\n")
    w("step-98-test/NOTES.md", "Route: core\nHours: 2\n## Reflection\nWhat I learned: a thing\nWhat was hard, and how I got past it: a thing\nWhat I will learn next on my own: a thing\n")
    sc3 = run("stepcheck", "step-98-test")
    cases += [
        ("a review written below a report's seal isn't flagged", "step-check.md` was changed" not in sc2 and "step-check.md` | yes" in sc2, True),
        ("stepcheck finds files kept in work/ and inside listed folders", "**missing**" not in sc3 and "`work/mock/my-answers.md` | yes" in sc3 and "`plan.md` | yes" in sc3, True),
        ("stepcheck skips an alternative and a step with no Check yourself round", "runs/chatgpt" not in sc3 and "Check yourself" not in sc3, True),
        ("stepcheck finds a missing file", sc, "`work/missing.md` is missing"),
        ("stepcheck finds a log row with no result", sc, 'no result for "Two"'),
        ("stepcheck finds an edited report", sc, "was changed after the checker saved it"),
    ]
    rep = Report("self-test", ["made-up files with planted mistakes, in a temporary folder"])
    rep.add("| Test | Result |"); rep.add("| --- | --- |")
    for name, out, want in cases:
        ok = out if want is True else want in out
        rep.add(f"| {name} | {'passed' if ok else '**FAILED**'} |")
        if not ok: rep.flag(f"Self-test failed: {name}. Don't trust the checker until this is fixed.")
    shutil.rmtree(d, ignore_errors=True)
    finish(rep, a.save)

def cmd_total(a):
    rows = read_table(a.file, a.table)
    sel = filtered(rows, [parse_where(w) for w in a.where], a.file)
    rep = Report(f"total of {a.file}", [f"`{a.file}`" + (f" (table {a.table})" if not a.file.endswith(".csv") else ""), "filters: " + (", ".join(a.where) or "none")])
    rep.add(f"| Measure | Result |"); rep.add("| --- | --- |")
    rep.add(f"| Rows in the file | {len(rows)} |"); rep.add(f"| Rows that pass the filters | {len(sel)} |")
    for col in a.sum:
        need(rows, col, a.file)
        vals = [(r, num(r.get(col))) for r in sel]
        bad = [r for r, v in vals if v is None and r.get(col, "") != ""]
        blank = [r for r, v in vals if r.get(col, "") == ""]
        rep.add(f"| Sum of `{col}` | {money(sum((v for _, v in vals if v is not None), Decimal(0)))} |")
        for r in bad: rep.flag(f"`{col}` isn't a number in row {list(r.values())[:2]}: '{r.get(col)}'")
        for r in blank: rep.flag(f"`{col}` is blank in row {list(r.values())[:2]}")
    if a.key:
        need(rows, a.key, a.file)
        dup = [k for k, n in Counter(r[a.key] for r in sel).items() if n > 1]
        rep.add(f"| Distinct `{a.key}` values | {len(set(r[a.key] for r in sel))} |")
        for k in dup: rep.flag(f"`{a.key}` {k} appears more than once")
    if a.by:
        need(rows, a.by, a.file)
        rep.add(""); rep.add(f"**By `{a.by}`:**"); rep.add("")
        rep.add(f"| `{a.by}` | Rows |" + "".join(f" Sum of `{c}` |" for c in a.sum)); rep.add("| --- | --- |" + " --- |" * len(a.sum))
        groups = defaultdict(list)
        for r in sel: groups[r[a.by]].append(r)
        for g in sorted(groups):
            rep.add(f"| {g} | {len(groups[g])} |" + "".join(f" {money(sum((num(r[c]) or Decimal(0) for r in groups[g]), Decimal(0)))} |" for c in a.sum))
    finish(rep, a.save)

def cmd_compare(a):
    A = filtered(read_table(a.first, a.table), [parse_where(w) for w in a.where], a.first)
    B = filtered(read_table(a.second, a.table2), [parse_where(w) for w in a.where2], a.second)
    kb = a.key2 or a.key
    need(A, a.key, a.first); need(B, kb, a.second)
    rep = Report(f"{a.first} against {a.second}", [f"first: `{a.first}`" + (f" where {', '.join(a.where)}" if a.where else ""), f"second: `{a.second}`" + (f" where {', '.join(a.where2)}" if a.where2 else ""), f"matched on `{a.key}`" + (f" = `{kb}`" if kb != a.key else "")])
    ma = defaultdict(list); mb = defaultdict(list)
    for r in A: ma[r[a.key]].append(r)
    for r in B: mb[r[kb]].append(r)
    va, vb = a.value, (a.value2 or a.value)
    rep.add("| | First | Second |"); rep.add("| --- | --- | --- |")
    rep.add(f"| Rows | {len(A)} | {len(B)} |")
    if va:
        need(A, va, a.first); need(B, vb, a.second)
        sa = sum((num(r[va]) or Decimal(0) for r in A), Decimal(0)); sb = sum((num(r[vb]) or Decimal(0) for r in B), Decimal(0))
        rep.add(f"| Total of `{va}` / `{vb}` | {money(sa)} | {money(sb)} |")
        if sa != sb: rep.flag(f"The totals differ by {money(sa - sb)}")
    if len(A) != len(B): rep.flag(f"The row counts differ: {len(A)} against {len(B)}")
    for k in sorted(set(ma) - set(mb)): rep.flag(f"{k} is only in the first file")
    for k in sorted(set(mb) - set(ma)): rep.flag(f"{k} is only in the second file")
    for k, rs in ma.items():
        if len(rs) > 1: rep.flag(f"{k} appears {len(rs)} times in the first file")
    for k, rs in mb.items():
        if len(rs) > 1: rep.flag(f"{k} appears {len(rs)} times in the second file")
    cols = [(c, c) for c in a.also] + ([(va, vb)] if va else [])
    for k in sorted(set(ma) & set(mb)):
        for ca, cb in cols:
            x, y = ma[k][0].get(ca, ""), mb[k][0].get(cb, "")
            nx, ny = num(x), num(y)
            same = (nx == ny) if (nx is not None and ny is not None) else (x.strip().lower() == y.strip().lower())
            if not same: rep.flag(f"{k}: `{ca}` is '{x}' in the first file and '{y}' in the second")
    rep.add(f"| Keys in both | {len(set(ma) & set(mb))} | |")
    finish(rep, a.save)

BANDS = [(0, "not yet due"), (30, "1-30"), (60, "31-60"), (90, "61-90")]
def band(days):
    if days <= 0: return "not yet due"
    for top, name in BANDS[1:]:
        if days <= top: return name
    return "over 90"

def same_band(x, y):
    n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("to", "").replace("days", "").replace("over", "90+") if s else "")
    return n(x) == n(y) or (n(x) in ("90+90", "9090") and n(y) in ("90+90", "9090"))

def cmd_ages(a):
    rows = read_table(a.file, a.table)
    need(rows, a.due, a.file)
    asof = dt.date.fromisoformat(a.asof)
    rep = Report(f"ages in {a.file} as of {a.asof}", [f"`{a.file}`", f"due date column `{a.due}`", f"as of {a.asof}", "bands: not yet due, 1-30, 31-60, 61-90, over 90; a row the file marks disputed keeps its own line"])
    totals = defaultdict(lambda: [0, Decimal(0)])
    for r in rows:
        key = r.get(a.key, "") if a.key else ""
        try:
            days = (asof - dt.date.fromisoformat(r[a.due])).days
        except ValueError:
            rep.flag(f"{key}: can't read the due date '{r[a.due]}'"); continue
        b = band(days)
        if a.band and "disput" in r.get(a.band, "").lower(): b = "disputed"
        if a.days and r.get(a.days, "") != "" and num(r[a.days]) != Decimal(max(days, 0)) and num(r[a.days]) != Decimal(days):
            rep.flag(f"{key}: the file says {r[a.days]} days overdue; from the due date it is {max(days, 0)}")
        if a.band and b != "disputed" and not same_band(r.get(a.band, ""), b):
            rep.flag(f"{key}: the file's band is '{r.get(a.band)}'; from the due date it is '{b}'")
        totals[b][0] += 1
        if a.amount: totals[b][1] += num(r.get(a.amount)) or Decimal(0)
    rep.add("| Band (worked out again) | Rows |" + (f" Sum of `{a.amount}` |" if a.amount else "")); rep.add("| --- | --- |" + (" --- |" if a.amount else ""))
    for name in ["not yet due", "1-30", "31-60", "61-90", "over 90", "disputed"]:
        if name in totals:
            rep.add(f"| {name} | {totals[name][0]} |" + (f" {money(totals[name][1])} |" if a.amount else ""))
    finish(rep, a.save)

def cmd_allocations(a):
    M = read_table(a.matches, a.table)
    P = read_table(a.payments); I = read_table(a.invoices)
    for c in (a.payment_col, a.invoice_col, a.applied_col): need(M, c, a.matches)
    pay = {r["payment_id"]: num(r["amount"]) for r in P}
    inv = {r["invoice_no"]: (num(r["amount"]) or 0) - (num(r["amount_paid"]) or 0) for r in I}
    rep = Report(f"allocations in {a.matches}", [f"matches: `{a.matches}`", f"payments: `{a.payments}`", f"invoices: `{a.invoices}` (open = amount minus amount_paid)"])
    used = defaultdict(Decimal); onto = defaultdict(Decimal); seen = set()
    for r in M:
        p, i, v = r[a.payment_col], r[a.invoice_col], num(r[a.applied_col])
        if p and p not in pay: rep.flag(f"{p} isn't in the payments file")
        if i and i not in inv: rep.flag(f"{i} isn't in the invoices file")
        if (p, i) in seen: rep.flag(f"{p} is applied to {i} more than once")
        seen.add((p, i))
        if v is not None and p: used[p] += v
        if v is not None and i: onto[i] += v
    for p, v in used.items():
        if p in pay and v > pay[p]: rep.flag(f"{p} is used for {money(v)}, more than its {money(pay[p])}")
    for i, v in onto.items():
        if i in inv and v > inv[i]: rep.flag(f"{i} gets {money(v)}, more than the {money(inv[i])} it had open")
    unused = [p for p in pay if p not in used]
    rep.add("| Measure | Result |"); rep.add("| --- | --- |")
    rep.add(f"| Payments in the payments file | {len(pay)}, totalling {money(sum(pay.values(), Decimal(0)))} |")
    rep.add(f"| Payments with something applied | {len(used)}, applying {money(sum(used.values(), Decimal(0)))} |")
    rep.add(f"| Payments with nothing applied | {len(unused)}: {', '.join(unused) or 'none'} |")
    finish(rep, a.save)

def cmd_figures(a):
    doc = open(a.document, encoding="utf-8").read()
    found = re.findall(r"(?<![\w.-])-?\(?[£$€]?\d{1,3}(?:,\d{3})*\.\d{2}\)?(?![\d])|(?<![\w.,-])\d+\.\d{2}(?![\d])", doc)
    known = {}
    for src in a.against:
        rows = read_table(src)
        cols = [c for c in (rows[0].keys() if rows else []) if all(num(r[c]) is not None for r in rows if r[c] != "")]
        for c in cols:
            vals = [num(r[c]) for r in rows if r[c] != ""]
            known.setdefault(sum(vals, Decimal(0)), f"the total of `{c}` in `{src}`")
            for r in rows:
                if num(r[c]) is not None: known.setdefault(num(r[c]), f"a value in the `{c}` column of `{src}`")
            for g in [k for k in (rows[0].keys() if rows else []) if k not in cols]:
                groups = defaultdict(Decimal)
                for r in rows: groups[r[g]] += num(r[c]) or Decimal(0)
                if len(groups) <= 12:
                    for k, v in groups.items(): known.setdefault(v, f"the total of `{c}` where `{g}` is {k} in `{src}`")
                if 2 < len(groups) <= 8:
                    # sums of several groups together, such as all the overdue bands
                    from itertools import combinations
                    names = sorted(groups)
                    for size in range(2, len(names)):
                        for combo in combinations(names, size):
                            known.setdefault(sum((groups[k] for k in combo), Decimal(0)), f"the total of `{c}` where `{g}` is {', '.join(combo)} in `{src}`")
    for extra in a.also:
        v = num(extra); known.setdefault(v, "a figure you checked earlier (given with --also)")
    rep = Report(f"figures in {a.document}", [f"document: `{a.document}`"] + [f"checked against: `{s}`" for s in a.against] + ([f"also: {', '.join(a.also)}"] if a.also else []))
    rep.add("| Figure in the document | Where it comes from |"); rep.add("| --- | --- |")
    for f in dict.fromkeys(found):
        v = num(f)
        if v in known: rep.add(f"| {f} | {known[v]} |")
        else:
            rep.add(f"| {f} | **not found in the checked files** |"); rep.flag(f"{f} in the document doesn't match any figure, total or group total in the checked files")
    finish(rep, a.save)

def required_files(step):
    """The files a step's What you will make list asks for, each with the places it may be.
    A path may sit in the step folder or in its work/ folder (some lists say "all in work/" once and
    then name files alone); a file named beside folders on the same line is inside each of them;
    anything in brackets with "if" ("if you also run it in ChatGPT") is an alternative, not required."""
    t = open(os.path.join(step, "README.md"), encoding="utf-8").read()
    s = t.find("## What you will make")
    if s < 0: return []
    e = t.find("\n## ", s + 5); out = []
    for line in t[s:e].splitlines():
        if not line.startswith("- ") or "Optional" in line[:12]: continue
        line = re.sub(r"\([^()]*\bif\b[^()]*\)", "", line)
        toks = [p for p in re.findall(r"`([^`]+)`", line) if ("/" in p or re.search(r"\.(md|png|csv|pdf|docx|xlsx|pptx)$", p)) and "<" not in p and "*" not in p]
        folders = [p for p in toks if p.endswith("/")]
        for p in toks:
            if "/" not in p and folders and p != "NOTES.md":
                for d in folders: out.append((d + p, [os.path.join(step, d, p), os.path.join(step, "work", d, p)]))
            elif p.startswith(("step-", "copperleaf/")): out.append((p, [p]))
            else: out.append((p, [os.path.join(step, p), os.path.join(step, "work", p)]))
    seen, uniq = set(), []
    for p, c in out:
        if p not in seen: seen.add(p); uniq.append((p, c))
    return uniq

def has_round(step):
    """True if the step's Learn first sends the learner to a chapter's Check yourself round."""
    t = open(os.path.join(step, "README.md"), encoding="utf-8").read()
    s = t.find("## Learn first"); e = t.find("\n## ", s + 5)
    return s >= 0 and "check-yourself" in t[s:e]

def cmd_files(a):
    readme = os.path.join(a.step, "README.md")
    if not os.path.exists(readme): sys.exit(f"Can't find {readme}.")
    rep = Report(f"files for {a.step}", [f"`{readme}`, its What you will make list"])
    rep.add("| File | Found? |"); rep.add("| --- | --- |")
    for p, cands in required_files(a.step):
        ok = any(os.path.exists(c.rstrip("/")) for c in cands)
        rep.add(f"| `{p}` | {'yes' if ok else '**missing**'} |")
        if not ok: rep.flag(f"`{p}` is missing")
    finish(rep, a.save)

# the column where the learner writes what they found, in the bootcamp's logs
LOG_COLS = ["Result", "What I found", "My verdict", "Passed?", "Checked?", "Confirmed by me"]

def cmd_stepcheck(a):
    finish(stepcheck_report(a.step), a.save)

def stepcheck_report(step):
    step = step.rstrip("/")
    readme = os.path.join(step, "README.md")
    if not os.path.exists(readme): sys.exit(f"Can't find {readme}.")
    t = open(readme, encoding="utf-8").read()
    rep = Report(f"step check of {step}", [f"`{readme}`: its What you will make list", f"every Markdown file in `{step}`"])
    # 1. the files the step asks for
    rep.add("**Files the step asks for**"); rep.add(""); rep.add("| File | Found? |"); rep.add("| --- | --- |")
    for p, cands in required_files(step):
        ok = any(os.path.exists(c.rstrip("/")) for c in cands)
        rep.add(f"| `{p}` | {'yes' if ok else '**missing**'} |")
        if not ok: rep.flag(f"`{p}` is missing")
    # 2. NOTES.md
    rep.add(""); rep.add("**NOTES.md**"); rep.add("")
    notes = os.path.join(step, "NOTES.md")
    if not os.path.exists(notes):
        rep.add("Missing."); rep.flag("`NOTES.md` is missing: do the step's Finish")
    else:
        n = open(notes, encoding="utf-8").read()
        route = re.search(r"^Route:\s*(.*)$", n, re.M); hours = re.search(r"^Hours:\s*(.*)$", n, re.M)
        checks = [("Route line", bool(route) and route.group(1).count("/") == 0 and route.group(1).strip() != ""),
                  ("Hours line with numbers", bool(hours) and "___" not in hours.group(1) and bool(re.search(r"\d", hours.group(1))))]
        refl = n[n.find("## Reflection"):] if "## Reflection" in n else ""
        for label in ("What I learned:", "What was hard, and how I got past it:", "What I will learn next on my own:"):
            m = re.search(re.escape(label) + r"[ \t]*(.*)", refl)
            checks.append((f"Reflection: {label.rstrip(':')}", bool(m) and len(m.group(1).strip()) > 3))
        if not has_round(step):
            pass
        elif "## Check yourself" in n:
            sec = n[n.find("## Check yourself"):]; sec = sec[:sec.find("\n## ", 5)] if "\n## " in sec[5:] else sec
            rows = [r for r in sec.splitlines() if re.match(r"\|\s*\d\.", r)]
            blank = [r.split("|")[1].strip() for r in rows if r.split("|")[2].strip() == ""]
            checks.append(("Check yourself scores", bool(rows) and not blank))
        else:
            checks.append(("Check yourself scores", False))
        rep.add("| Part | Filled in? |"); rep.add("| --- | --- |")
        for label, ok in checks:
            rep.add(f"| {label} | {'yes' if ok else '**no**'} |")
            if not ok: rep.flag(f"`NOTES.md`: {label} isn't filled in (layout in docs/notes-template.md)")
    # 3. logs and reports
    logs, reports = [], []
    for root, _, fs in os.walk(step):
        for f in sorted(fs):
            if not f.endswith(".md") or f in ("README.md",): continue
            p = os.path.join(root, f)
            if "/start/" in p + "/": continue
            text = open(p, encoding="utf-8").read()
            if f.endswith("-review.md"): continue  # Claude's reviews hold no log of the learner's
            if text.startswith("# Checker report:"):
                reports.append((p, sealed_ok(text))); continue
            for rows in md_tables(p):
                col = next((c for c in LOG_COLS if rows and c in rows[0]), None)
                if col:
                    logs.append((p, len(rows), [r for r in rows if not r.get(col, "").strip()]))
    rep.add(""); rep.add("**Check logs** (tables where you write what you found)"); rep.add("")
    if not logs: rep.add("None found."); rep.flag("No check log (a table with a Result, What I found, My verdict, Passed? or Confirmed by me column) was found in the step's folder")
    else:
        rep.add("| Log | Rows | Rows with no result |"); rep.add("| --- | --- | --- |")
        for p, nrows, blank in logs:
            rep.add(f"| `{p}` | {nrows} | {len(blank)} |")
            for r in blank:
                first = list(r.values())[0] if r else ""
                rep.flag(f"`{p}`: no result for \"{first[:70]}\" (fine only if it is a ➕ instruction you skipped)")
    rep.add(""); rep.add("**Checker reports**"); rep.add("")
    if not reports: rep.add("None in this step's folder.")
    else:
        rep.add("| Report | Unedited? |"); rep.add("| --- | --- |")
        for p, ok in reports:
            rep.add(f"| `{p}` | {'yes' if ok else ('**edited**' if ok is False else 'no seal (made before seals were added)')} |")
            if ok is False: rep.flag(f"`{p}` was changed after the checker saved it: run that check again")
            ex = re.search(r"## Exceptions to look into \((\d+)\)", open(p, encoding="utf-8").read())
            if ex and int(ex.group(1)) > 0:
                rep.add(f"| ↳ {ex.group(1)} exception(s) | each must be looked into and logged |")
    return rep

def main():
    ap = argparse.ArgumentParser(description="work-checker: arithmetic and comparisons, no AI.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    def common(p): p.add_argument("--save", help="also save the report as this Markdown file")
    p = sub.add_parser("inspect"); p.add_argument("file"); common(p); p.set_defaults(f=cmd_inspect)
    p = sub.add_parser("selftest"); common(p); p.set_defaults(f=cmd_selftest)
    p = sub.add_parser("total"); p.add_argument("file"); p.add_argument("--table", type=int, default=1)
    p.add_argument("--sum", action="append", default=[]); p.add_argument("--where", action="append", default=[])
    p.add_argument("--key"); p.add_argument("--by"); common(p); p.set_defaults(f=cmd_total)
    p = sub.add_parser("compare"); p.add_argument("first"); p.add_argument("second"); p.add_argument("--key", required=True)
    p.add_argument("--key2"); p.add_argument("--value"); p.add_argument("--value2"); p.add_argument("--also", action="append", default=[])
    p.add_argument("--where", action="append", default=[]); p.add_argument("--where2", action="append", default=[])
    p.add_argument("--table", type=int, default=1); p.add_argument("--table2", type=int, default=1); common(p); p.set_defaults(f=cmd_compare)
    p = sub.add_parser("ages"); p.add_argument("file"); p.add_argument("--due", default="due_date"); p.add_argument("--asof", default="2026-11-02")
    p.add_argument("--days"); p.add_argument("--band"); p.add_argument("--amount"); p.add_argument("--key", default="invoice_no")
    p.add_argument("--table", type=int, default=1); common(p); p.set_defaults(f=cmd_ages)
    p = sub.add_parser("allocations"); p.add_argument("matches"); p.add_argument("--payments", default="copperleaf/payments-week-44.csv")
    p.add_argument("--invoices", default="copperleaf/invoices.csv"); p.add_argument("--payment-col", default="payment_id")
    p.add_argument("--invoice-col", default="invoice_no"); p.add_argument("--applied-col", default="amount_applied")
    p.add_argument("--table", type=int, default=1); common(p); p.set_defaults(f=cmd_allocations)
    p = sub.add_parser("figures"); p.add_argument("document"); p.add_argument("--against", action="append", required=True)
    p.add_argument("--also", action="append", default=[]); common(p); p.set_defaults(f=cmd_figures)
    p = sub.add_parser("files"); p.add_argument("step"); common(p); p.set_defaults(f=cmd_files)
    p = sub.add_parser("stepcheck"); p.add_argument("step"); common(p); p.set_defaults(f=cmd_stepcheck)
    a = ap.parse_args(); a.f(a)

if __name__ == "__main__":
    main()
