#!/usr/bin/env python3
"""US Treasury bill rates for seven lengths of loan, each working day since 2002, from the US Treasury.

python3 scripts/build.py            fetch this year and last, add to data/
python3 scripts/build.py --full     fetch every year, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
Python standard library only.
"""
import csv, datetime, gzip, io, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{y}/all?type=daily_treasury_bill_rates&field_tdr_date_value={y}&page&_format=csv"
RAW, OUT = ROOT / "archive" / "treasury-bill-rates.csv.gz", ROOT / "data" / "daily.csv"
START = {4: "2002-01-02", 6: "2025-02-18", 8: "2018-10-16", 13: "2002-01-02", 17: "2022-10-19", 26: "2002-01-02", 52: "2008-06-03"}   # first day of each term
KIND = {"yield": "COUPON EQUIVALENT", "discount": "BANK DISCOUNT"}
today = datetime.date.today(); day = datetime.date.fromisoformat
def get(y):
    new_year = y == today.year and (today.month, today.day) < (1, 8)   # no file, or no rows, in the first days of a year
    for i in range(5):
        try: s = urllib.request.urlopen(urllib.request.Request(URL.format(y=y), headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=120).read().decode("utf-8-sig"); break
        except OSError as e:
            if getattr(e, "code", 0) == 404 and new_year: return ""
            if i == 4: raise
            time.sleep(10 * (i + 1))
    if new_year and (not s.startswith("Date") or "\n" not in s.strip()): return ""
    assert s.startswith("Date") and s.count("\n") > (240 if y < today.year else 0), ("bad file", y, s[:80]); return s.rstrip("\n") + "\n"
if "--offline" in sys.argv: text = gzip.decompress(RAW.read_bytes()).decode()
else:
    text = ""
    for y in range(2002 if "--full" in sys.argv else today.year - 1, today.year + 1): text += get(y); time.sleep(2)
    if "--full" in sys.argv: RAW.write_bytes(gzip.compress(text.encode(), 9, mtime=0))
new, head, holes = {}, None, []   # holes: single blanks in the source, such as 21 December 2009
for r in csv.reader(io.StringIO(text)):   # yearly files one after another, each with its own heading
    if not r: continue
    if r[0] == "Date": head = [h.strip() for h in r]; assert set(head[1:]) <= {f"{t} WEEKS {k}" for t in START for k in KIND.values()}, ("new or renamed column", head); continue
    v = dict(zip(head, (x.strip() for x in r))); m, d, y = r[0].split("/"); k = f"{y}-{m}-{d}"; assert len(r) == len(head) and k not in new, ("repeated day or odd row", r)
    row = {"date": k, **{f"{n}_{t}_week": f"{float(x):.2f}" if (x := v.get(f"{t} WEEKS {w}", "")) and k >= START[t] else "" for n, w in KIND.items() for t in START}}
    if not any(list(row.values())[1:]): continue   # a holiday with an empty row
    for t in START:
        a, b = row[f"yield_{t}_week"], row[f"discount_{t}_week"]; assert bool(a) == bool(b) and (bool(a) or k < START[t] or len(holes) < 4), ("blank or unexpected value", k, t, a, b)
        if not a and k >= START[t]: holes.append((k, t))
        if a:
            q = float(b) / 100; n = t * 7; y1 = 100 * 365 * q / (360 - q * n)   # the yield that follows from the discount, exact enough up to 26 weeks
            assert -.5 < float(a) < 12 and abs(float(a) - y1) <= (.03 if t < 52 else .15), ("yield does not follow from the discount rate", k, t, a, b, round(y1, 3))
    new[k] = row
old = {r["date"]: r for r in csv.DictReader(open(OUT))} if OUT.exists() and "--full" not in sys.argv and "--offline" not in sys.argv else {}
assert not [d for d in old if d >= min(new) and d not in new], "published days gone"
rows = [({**old, **new})[d] for d in sorted({**old, **new})]
assert rows[0]["date"] == "2002-01-02" and len(rows) >= 6249 and all((day(b["date"]) - day(a["date"])).days <= 6 for a, b in zip(rows, rows[1:])), ("days missing", len(rows))
if "--offline" not in sys.argv: assert (today - day(rows[-1]["date"])).days <= 8, ("source has stopped", rows[-1]["date"])
with open(OUT, "w", newline="") as h: w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), "days to", rows[-1])
