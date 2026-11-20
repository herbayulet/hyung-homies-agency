"""Cost ledger and daily budget guard.

usage: python biaya.py add --item "VPS" --amount 105000 [--currency IDR] [--note ...]
       python biaya.py week            total per currency, last 7 days
       python biaya.py check --daily-limit 3 [--weekly-limit 45] [--monthly-limit 100] [--currency USD]
                                     exit 1 when any window (today, last 7d, last 30d) >= its limit
       python biaya.py --selftest
CSV: biaya.csv (date,item,amount,currency,note). Override with --file.
"""
import argparse, csv, sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

HEAD = ["date", "item", "amount", "currency", "note"]


def read(path):
    p = Path(path)
    if not p.exists():
        return []
    with p.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def add(path, item, amount, currency="IDR", note="", day=None):
    p = Path(path)
    new = not p.exists()
    with p.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(HEAD)
        w.writerow([day or date.today().isoformat(), item, amount, currency, note])


def total(rows, since, currency=None):
    t = defaultdict(float)
    for r in rows:
        if r["date"] >= since and (currency is None or r["currency"] == currency):
            t[r["currency"]] += float(r["amount"])
    return dict(t)


def over_limit(rows, limit, currency="IDR", today=None):
    today = today or date.today().isoformat()
    spent = sum(float(r["amount"]) for r in rows if r["date"] == today and r["currency"] == currency)
    return spent >= limit, spent


def windows(rows, currency="IDR", today=None):
    """Spent today, in the last 7 days and in the last 30 days (today included)."""
    t = date.fromisoformat(today) if today else date.today()
    out = []
    for n in (0, 6, 29):
        since = (t - timedelta(days=n)).isoformat()
        out.append(sum(float(r["amount"]) for r in rows
                       if since <= r["date"] <= t.isoformat() and r["currency"] == currency))
    return tuple(out)


def selftest():
    import tempfile, os
    d = tempfile.mkdtemp(); f = os.path.join(d, "b.csv")
    add(f, "vps", 105000, day="2026-11-20"); add(f, "tokens", 2.5, "USD", day="2026-11-20")
    rows = read(f)
    assert total(rows, "2026-11-14") == {"IDR": 105000.0, "USD": 2.5}
    assert over_limit(rows, 100000, "IDR", "2026-11-20") == (True, 105000.0)
    assert over_limit(rows, 200000, "IDR", "2026-11-20")[0] is False
    assert over_limit(rows, 1, "IDR", "2026-11-21") == (False, 0)
    add(f, "tokens", 4, "USD", day="2026-11-15")
    assert windows(read(f), "USD", "2026-11-20") == (2.5, 6.5, 6.5)
    assert windows(read(f), "USD", "2026-11-22") == (0, 2.5, 6.5)
    assert windows(read(f), "USD", "2026-12-20") == (0, 0, 0)
    print("biaya selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", choices=["add", "week", "check"])
    ap.add_argument("--file", default="biaya.csv"); ap.add_argument("--item"); ap.add_argument("--amount", type=float)
    ap.add_argument("--currency", default="IDR"); ap.add_argument("--note", default="")
    ap.add_argument("--daily-limit", type=float); ap.add_argument("--weekly-limit", type=float)
    ap.add_argument("--monthly-limit", type=float); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.cmd == "add":
        if not a.item or a.amount is None:
            ap.error("add needs --item and --amount")
        add(a.file, a.item, a.amount, a.currency, a.note)
        print("ok")
    elif a.cmd == "week":
        since = (date.today() - timedelta(days=6)).isoformat()
        print(total(read(a.file), since) or "[BELUM ADA DATA]")
    elif a.cmd == "check":
        if a.daily_limit is None:
            ap.error("check needs --daily-limit")
        day, week, month = windows(read(a.file), a.currency)
        lims = [("today", day, a.daily_limit), ("7d", week, a.weekly_limit), ("30d", month, a.monthly_limit)]
        lims = [(n, v, l) for n, v, l in lims if l is not None]
        over = any(v >= l for _, v, l in lims)
        print("  ".join(f"{n} {v:g}/{l:g} {a.currency}" for n, v, l in lims) + ("  OVER: agency sleeps" if over else ""))
        sys.exit(1 if over else 0)
    else:
        ap.error("command required")


if __name__ == "__main__":
    main()
