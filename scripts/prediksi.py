"""Analisis sebelum posting: sebaran hasil nyata klip dengan skor serupa, dan peluang balik modal.

usage: python prediksi.py --score 78 [--rate-per-1k 0.5] [--biaya-per-klip 0.3] [--file scoreboard.csv]
       python prediksi.py --selftest
Semua angka berasal dari scoreboard.csv (views 72 jam yang diketik manusia) dan tarif yang kamu beri.
Di bawah MIN_POSTS posting selesai, skrip menolak memberi angka: "[BELUM ADA DATA]".
Hasilnya sebaran masa lalu, bukan janji. Pendapatan baru nyata kalau berstatus paid di payouts.csv.
"""
import argparse, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scoreboard import MIN_POSTS, read  # noqa: E402

BAND, MIN_BAND, Z80 = 10, 8, 1.2816


def quantile(xs, q):
    xs = sorted(xs)
    k = (len(xs) - 1) * q
    lo = int(k)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def wilson(hits, n, z=Z80):
    """Interval keyakinan 80% untuk proporsi. Lebar karena sampel kecil, itu disengaja."""
    p = hits / n
    d = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / d
    half = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return max(0.0, mid - half), min(1.0, mid + half)


def analyze(rows, score, rate=None, cost=None):
    done = [(float(r["score"]), float(r["views_72h"])) for r in rows if r.get("score") and r.get("views_72h")]
    if len(done) < MIN_POSTS:
        return [f"[BELUM ADA DATA] {len(done)} posting punya views 72 jam, butuh {MIN_POSTS}. Tidak ada angka views, peluang, atau uang."]
    near = [v for s, v in done if abs(s - score) <= BAND]
    out = []
    if len(near) >= MIN_BAND:
        views, basis = near, f"{len(near)} posting dengan skor {score - BAND:g} sampai {score + BAND:g}"
    else:
        views, basis = [v for _, v in done], f"semua {len(done)} posting (pita skor hanya {len(near)} posting, kurang dari {MIN_BAND})"
    out.append(f"Dasar: {basis}.")
    out.append(f"Views 72 jam, sebaran masa lalu: rendah {quantile(views, .25):,.0f} | tengah {quantile(views, .5):,.0f} | tinggi {quantile(views, .75):,.0f} (kuartil 1, median, kuartil 3).")
    if rate is None:
        out.append("Uang: tarif kampanye belum diisi, tidak ada angka uang.")
        return out
    rev = [v / 1000 * rate for v in views]
    out.append(f"Estimasi bayaran dari tarif {rate:g} per 1000 views: rendah {quantile(rev, .25):,.2f} | tengah {quantile(rev, .5):,.2f} | tinggi {quantile(rev, .75):,.2f}.")
    if cost is None:
        out.append("Peluang balik modal: biaya per klip belum diisi.")
    else:
        hit = sum(r >= cost for r in rev)
        lo, hi = wilson(hit, len(rev))
        out.append(f"Peluang bayaran menutup biaya {cost:g}: {hit}/{len(rev)} posting serupa menutup. Rentang keyakinan 80%: {lo:.0%} sampai {hi:.0%}.")
    out.append("Ini sebaran masa lalu, bukan janji. Pendapatan nyata hanya yang berstatus paid.")
    return out


def selftest():
    assert quantile([1, 2, 3, 4, 5], .5) == 3 and quantile([10], .25) == 10 and quantile([0, 10], .5) == 5
    lo, hi = wilson(5, 10)
    assert 0 < lo < 0.5 < hi < 1 and wilson(0, 5)[0] < 1e-9 and wilson(5, 5)[1] > 1 - 1e-9 and wilson(0, 5)[1] > 0.1
    assert "BELUM ADA DATA" in analyze([{"score": "70", "views_72h": "9"}], 70)[0]
    rows = [{"score": str(40 + i * 2), "views_72h": str(1000 * (i + 1))} for i in range(30)]
    out = analyze(rows, 70, 1.0, 10.0)
    assert out[0].startswith("Dasar: ") and "tengah" in out[1]
    assert "Peluang bayaran menutup biaya 10" in out[3]
    assert "tarif kampanye belum diisi" in analyze(rows, 70)[2]
    assert "semua 30 posting" in analyze(rows, 5)[0]
    print("prediksi selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--score", type=float); ap.add_argument("--rate-per-1k", type=float)
    ap.add_argument("--biaya-per-klip", type=float); ap.add_argument("--file", default="scoreboard.csv")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.score is None:
        ap.error("--score wajib")
    print("\n".join(analyze(read(a.file), a.score, a.rate_per_1k, a.biaya_per_klip)))


if __name__ == "__main__":
    main()
