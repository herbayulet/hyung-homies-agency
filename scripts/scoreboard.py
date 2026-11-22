"""Record views into scoreboard.csv and compare with the post-pack score.

usage: python scoreboard.py add --post-id X --platform tiktok --score 72 [--jenis klip|brand] [--date ...]
       python scoreboard.py views --post-id X --platform tiktok --hours 24 --views 1500
       python scoreboard.py report
       python scoreboard.py --selftest
Views come from the human (or a read-only analytics export). Nothing here posts anything.
Report refuses to judge the rubric below MIN_POSTS rows with 72h views.
"""
import argparse, csv
from datetime import date
from pathlib import Path

MIN_POSTS = 20
COLS = ["post_id", "date", "platform", "score", "views_12h", "views_24h", "views_72h", "jenis"]
JENIS = ["klip", "brand"]  # klip = clip of a creator, brand = own brand content; old rows without it count as klip


def read(path):
    p = Path(path)
    if not p.exists():
        return []
    with p.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:  # legacy rows and hand edits ("Klip ") normalise to a valid jenis
        r["jenis"] = (r.get("jenis") or "klip").strip().lower()
    return rows


def write(path, rows):
    with Path(path).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in COLS})


def find(rows, post_id, platform):
    return next((r for r in rows if r["post_id"] == post_id and r["platform"] == platform), None)


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    for k, i in enumerate(order):
        r[i] = float(k)
    return r


def spearman(xs, ys):
    n = len(xs)
    if n < 3:
        return None
    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den if den else None


def report(rows):
    # the rubric scores clips only, brand posts would skew the correlation
    done = [r for r in rows if r.get("views_72h") and r.get("score") and (r.get("jenis") or "klip") == "klip"]
    if len(done) < MIN_POSTS:
        return f"{len(done)} posts with 72h views, need {MIN_POSTS}: sample too small to judge the rubric"
    rho = spearman([float(r["score"]) for r in done], [float(r["views_72h"]) for r in done])
    return f"{len(done)} posts, rank correlation score vs 72h views: {rho:.2f} (correlation, not proof)"


def selftest():
    assert spearman([1, 2, 3, 4], [10, 20, 30, 40]) == 1.0
    assert spearman([1, 2, 3, 4], [40, 30, 20, 10]) == -1.0
    assert spearman([1, 2], [1, 2]) is None
    assert "too small" in report([{"views_72h": "5", "score": "50"}])
    rows = [{"post_id": str(i), "score": str(i), "views_72h": str(i * 10)} for i in range(25)]
    assert "1.00" in report(rows)
    mixed = rows + [{"post_id": "b", "score": "1", "views_72h": "999999", "jenis": "brand"}]
    assert report(mixed) == report(rows)  # brand rows ignored
    print("scoreboard selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", choices=["add", "views", "report"])
    ap.add_argument("--file", default="scoreboard.csv"); ap.add_argument("--post-id"); ap.add_argument("--platform")
    ap.add_argument("--score", type=float); ap.add_argument("--jenis", choices=JENIS, default="klip"); ap.add_argument("--hours", type=int, choices=[12, 24, 72]); ap.add_argument("--views", type=int)
    ap.add_argument("--date", default=date.today().isoformat()); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.score is not None and not 0 <= a.score <= 100:
        ap.error("--score harus 0 sampai 100")
    if a.views is not None and a.views < 0:
        ap.error("--views tidak boleh negatif")
    rows = read(a.file)
    if a.cmd == "add":
        if not (a.post_id and a.platform):
            ap.error("add needs --post-id and --platform")
        if find(rows, a.post_id, a.platform):
            ap.error("already exists")
        rows.append({"post_id": a.post_id, "date": a.date, "platform": a.platform, "score": "" if a.score is None else f"{a.score:g}", "jenis": a.jenis})
        write(a.file, rows); print("ok")
    elif a.cmd == "views":
        r = find(rows, a.post_id or "", a.platform or "")
        if not (r and a.hours and a.views is not None):
            ap.error("views needs an existing post, --hours and --views")
        r[f"views_{a.hours}h"] = str(a.views)
        write(a.file, rows); print("ok")
    elif a.cmd == "report":
        print(report(rows))
    else:
        ap.error("command required")


if __name__ == "__main__":
    main()
