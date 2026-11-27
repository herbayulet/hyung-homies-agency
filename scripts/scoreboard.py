"""Record views into scoreboard.csv and compare with the post-pack score.

usage: python scoreboard.py add --post-id X --platform tiktok --score 72 [--jenis klip|brand] [--length-sec 28] [--hook "..."] [--pillar x] [--date ...]
       python scoreboard.py views --post-id X --platform tiktok --hours 24 --views 1500
       python scoreboard.py retensi --post-id X --platform tiktok --skip3s 31 --watch-s 8.4 --full-pct 22
       python scoreboard.py report
       python scoreboard.py --selftest
Views and retention come from the human or a read-only analytics export. Nothing here posts anything.
Retention names per platform: Instagram reels_skip_rate (skip3s), ig_reels_avg_watch_time (watch_s),
TikTok video_view_retention and full_video_watched_rate, YouTube audienceWatchRatio (full_pct).
Report refuses to judge the rubric or retention medians below MIN_POSTS rows.
"""
import argparse, csv
from datetime import date
from pathlib import Path

MIN_POSTS = 20
COLS = ["post_id", "date", "platform", "score", "views_12h", "views_24h", "views_72h", "jenis",
        "length_sec", "hook", "pillar", "skip3s", "watch_s", "full_pct"]
RETENSI = ["skip3s", "watch_s", "full_pct"]  # percent skipped in 3s, average watch seconds, percent watched to the end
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


def median(xs):
    s = sorted(xs)
    n = len(s)
    if not n:
        return None
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def retensi_report(rows):
    # medians per platform, so a reels number is never averaged against a shorts number
    out = []
    by_platform = {}
    for r in rows:
        got = [r.get(c) for c in RETENSI if r.get(c) not in (None, "")]
        if got:
            by_platform.setdefault(r["platform"], []).append(r)
    for platform, rs in sorted(by_platform.items()):
        parts = []
        for col, label in (("skip3s", "skip 3s %"), ("watch_s", "watch s"), ("full_pct", "full %")):
            vals = [float(r[col]) for r in rs if r.get(col) not in (None, "")]
            if vals:
                parts.append(f"{label} {median(vals):g} (n={len(vals)})")
        if parts:
            out.append(f"{platform}: " + ", ".join(parts))
    if not out:
        return []
    if len(by_platform) and max(len(v) for v in by_platform.values()) < MIN_POSTS:
        out.append(f"under {MIN_POSTS} posts with retention: direction only, not a verdict")
    return out


def report(rows):
    # the rubric scores clips only, brand posts would skew the correlation
    done = [r for r in rows if r.get("views_72h") and r.get("score") and (r.get("jenis") or "klip") == "klip"]
    if len(done) < MIN_POSTS:
        head = f"{len(done)} posts with 72h views, need {MIN_POSTS}: sample too small to judge the rubric"
    else:
        rho = spearman([float(r["score"]) for r in done], [float(r["views_72h"]) for r in done])
        head = f"{len(done)} posts, rank correlation score vs 72h views: {rho:.2f} (correlation, not proof)"
    return "\n".join([head] + retensi_report(rows))


def selftest():
    assert spearman([1, 2, 3, 4], [10, 20, 30, 40]) == 1.0
    assert spearman([1, 2, 3, 4], [40, 30, 20, 10]) == -1.0
    assert spearman([1, 2], [1, 2]) is None
    assert "too small" in report([{"views_72h": "5", "score": "50"}])
    rows = [{"post_id": str(i), "score": str(i), "views_72h": str(i * 10)} for i in range(25)]
    assert "1.00" in report(rows)
    mixed = rows + [{"post_id": "b", "score": "1", "views_72h": "999999", "jenis": "brand"}]
    assert report(mixed) == report(rows)  # brand rows ignored
    assert median([1, 2, 3]) == 2 and median([1, 2]) == 1.5 and median([]) is None
    assert retensi_report([]) == []
    ig = [{"platform": "ig", "skip3s": v} for v in ("31", "33", "40")]
    assert "ig: skip 3s % 33 (n=3)" in "\n".join(retensi_report(ig))
    assert "direction only" in "\n".join(retensi_report(ig))
    assert "skip 3s" not in "\n".join(retensi_report([{"platform": "ig", "skip3s": ""}]))
    print("scoreboard selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", choices=["add", "views", "retensi", "report"])
    ap.add_argument("--file", default="scoreboard.csv"); ap.add_argument("--post-id"); ap.add_argument("--platform")
    ap.add_argument("--score", type=float); ap.add_argument("--jenis", choices=JENIS, default="klip"); ap.add_argument("--hours", type=int, choices=[12, 24, 72]); ap.add_argument("--views", type=int)
    ap.add_argument("--length-sec", type=int); ap.add_argument("--hook"); ap.add_argument("--pillar")
    ap.add_argument("--skip3s", type=float); ap.add_argument("--watch-s", type=float); ap.add_argument("--full-pct", type=float)
    ap.add_argument("--date", default=date.today().isoformat()); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.score is not None and not 0 <= a.score <= 100:
        ap.error("--score harus 0 sampai 100")
    if a.views is not None and a.views < 0:
        ap.error("--views tidak boleh negatif")
    if a.length_sec is not None and a.length_sec <= 0:
        ap.error("--length-sec harus lebih dari 0")
    for name, val in (("--skip3s", a.skip3s), ("--full-pct", a.full_pct)):
        if val is not None and not 0 <= val <= 100:
            ap.error(f"{name} harus 0 sampai 100")
    if a.watch_s is not None and a.watch_s < 0:
        ap.error("--watch-s tidak boleh negatif")
    rows = read(a.file)
    if a.cmd == "add":
        if not (a.post_id and a.platform):
            ap.error("add needs --post-id and --platform")
        if find(rows, a.post_id, a.platform):
            ap.error("already exists")
        rows.append({"post_id": a.post_id, "date": a.date, "platform": a.platform, "score": "" if a.score is None else f"{a.score:g}",
                     "jenis": a.jenis, "length_sec": "" if a.length_sec is None else str(a.length_sec),
                     "hook": a.hook or "", "pillar": a.pillar or ""})
        write(a.file, rows); print("ok")
    elif a.cmd == "views":
        r = find(rows, a.post_id or "", a.platform or "")
        if not (r and a.hours and a.views is not None):
            ap.error("views needs an existing post, --hours and --views")
        r[f"views_{a.hours}h"] = str(a.views)
        write(a.file, rows); print("ok")
    elif a.cmd == "retensi":
        r = find(rows, a.post_id or "", a.platform or "")
        given = {"skip3s": a.skip3s, "watch_s": a.watch_s, "full_pct": a.full_pct}
        if not r or all(v is None for v in given.values()):
            ap.error("retensi needs an existing post and at least one of --skip3s, --watch-s, --full-pct")
        for k, v in given.items():
            if v is not None:
                r[k] = f"{v:g}"
        write(a.file, rows); print("ok")
    elif a.cmd == "report":
        print(report(rows))
    else:
        ap.error("command required")


if __name__ == "__main__":
    main()
