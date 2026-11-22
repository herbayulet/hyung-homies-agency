"""Analisis sebelum posting: sebaran hasil nyata posting dengan skor serupa, dan seberapa sering bayarannya menutup biaya.

usage: python prediksi.py --score 78 [--rate-per-1k 0.5] [--biaya-per-klip 0.3] [--file scoreboard.csv]
       python prediksi.py --selftest
Semua angka berasal dari scoreboard.csv (views 72 jam yang diketik manusia) dan tarif yang kamu beri.
Di bawah MIN_POSTS posting selesai, skrip menolak memberi angka: "[BELUM ADA DATA]".
Hasilnya gambaran posting masa lalu, bukan ramalan posting berikutnya. Pendapatan nyata hanya yang berstatus paid.
"""
import argparse, math, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scoreboard import MIN_POSTS, read  # noqa: E402

BAND, Z80 = 10, 1.2816
LIMITS = ("Batas data: hanya klip yang sudah diposting (klip skor rendah yang tidak diposting tidak ada di sini), "
          "views diketik manusia sehingga posting yang tidak dicatat hilang, dan semua platform serta jenis konten dicampur. "
          "Kemungkinan besar hasilnya lebih optimistis daripada kenyataan.")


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


def valid_rows(rows):
    """(skor, views) dari baris yang skornya angka 0..100 dan views-nya bilangan bulat tanpa pemisah. Sisanya dihitung dilewati."""
    ok, skipped = [], 0
    for r in rows:
        s, v = (r.get("score") or "").strip(), (r.get("views_72h") or "").strip()
        if not s and not v:
            continue  # belum selesai, bukan data rusak
        try:
            sc = float(s)
        except ValueError:
            sc = math.nan
        if re.fullmatch(r"\d+", v) and math.isfinite(sc) and 0 <= sc <= 100:
            ok.append((sc, float(v)))
        elif s and v:
            skipped += 1
    return ok, skipped


def analyze(rows, score, rate=None, cost=None):
    done, skipped = valid_rows(rows)
    note = [f"{skipped} baris dilewati: skor bukan angka 0 sampai 100 atau views bukan bilangan bulat (contoh salah: 1.500, 1,5k)."] if skipped else []
    if len(done) < MIN_POSTS:
        return note + [f"[BELUM ADA DATA] {len(done)} posting punya views 72 jam yang sah, butuh {MIN_POSTS}. Tidak ada angka views, peluang, atau uang."]
    near = [v for s, v in done if abs(s - score) <= BAND]
    if len(near) >= MIN_POSTS:
        views, basis = near, f"{len(near)} posting dengan skor {score - BAND:g} sampai {score + BAND:g}"
    else:
        views, basis = [v for _, v in done], f"semua {len(done)} posting (hanya {len(near)} posting berskor {score - BAND:g} sampai {score + BAND:g}, kurang dari {MIN_POSTS})"
    out = note + [f"Dasar: {basis}."]
    out.append(f"Views 72 jam pada posting-posting itu: seperempat terendah di bawah {quantile(views, .25):,.0f}, tengah {quantile(views, .5):,.0f}, seperempat tertinggi di atas {quantile(views, .75):,.0f}. Ini sebaran masa lalu, bukan harapan.")
    if rate is None:
        out.append("Uang: tarif per 1000 views belum diisi, tidak ada angka uang.")
        out.append(LIMITS)
        return out
    rev = [v / 1000 * rate for v in views]
    out.append(f"Jika tarif {rate:g} per 1000 views dipakai pada views itu: bayaran {quantile(rev, .25):,.2f} (seperempat terendah), {quantile(rev, .5):,.2f} (tengah), {quantile(rev, .75):,.2f} (seperempat tertinggi). Estimasi, bukan pendapatan.")
    if cost is None:
        out.append("Menutup biaya: biaya per klip belum diisi.")
    else:
        hit = sum(r >= cost for r in rev)
        lo, hi = wilson(hit, len(rev))
        out.append(f"Dari {len(rev)} posting serupa, {hit} bayarannya menutup biaya {cost:g}. Rentang keyakinan 80% untuk proporsi posting seperti itu: {lo:.0%} sampai {hi:.0%}. Bukan peluang posting berikutnya.")
    out.append(LIMITS)
    return out


def selftest():
    assert quantile([1, 2, 3, 4, 5], .5) == 3 and quantile([10], .25) == 10 and quantile([0, 10], .5) == 5
    lo, hi = wilson(5, 10)
    assert 0 < lo < 0.5 < hi < 1 and wilson(0, 5)[0] < 1e-9 and wilson(5, 5)[1] > 1 - 1e-9 and wilson(0, 5)[1] > 0.1
    assert "BELUM ADA DATA" in analyze([{"score": "70", "views_72h": "9"}], 70)[0]
    bad = [{"score": "70", "views_72h": v} for v in ("1.500", "1,500", "1.2k", "nan", "-5", "inf")]
    ok, skipped = valid_rows(bad)
    assert ok == [] and skipped == 6
    assert valid_rows([{"score": "nan", "views_72h": "5"}, {"score": "101", "views_72h": "5"}, {"score": "", "views_72h": ""}]) == ([], 2)
    rows = [{"score": str(30 + i), "views_72h": str(1000 * (i + 1))} for i in range(40)]
    out = analyze(rows, 35, 1.0, 10.0)
    assert out[0].startswith("Dasar: semua 40") and "tengah" in out[1] and "Dari 40 posting serupa" in out[3] and out[-1] == LIMITS
    rows2 = [{"score": "70", "views_72h": str(100 * (i + 1))} for i in range(25)]
    assert analyze(rows2, 72)[0].startswith("Dasar: 25 posting dengan skor 62 sampai 82")
    assert "tarif per 1000 views belum diisi" in analyze(rows, 70)[2]
    assert analyze(rows + [{"score": "50", "views_72h": "1.500"}], 70)[0].startswith("1 baris dilewati")
    print("prediksi selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--score", type=float); ap.add_argument("--rate-per-1k", type=float)
    ap.add_argument("--biaya-per-klip", type=float); ap.add_argument("--file", default="scoreboard.csv")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.score is None or not (math.isfinite(a.score) and 0 <= a.score <= 100):
        ap.error("--score wajib dan harus angka 0 sampai 100")
    for name, v in (("--rate-per-1k", a.rate_per_1k), ("--biaya-per-klip", a.biaya_per_klip)):
        if v is not None and not (math.isfinite(v) and v > 0):
            ap.error(f"{name} harus angka lebih dari 0")
    if not Path(a.file).exists():
        ap.error(f"berkas {a.file} tidak ada: jalankan dari folder halaman klien atau beri --file")
    print("\n".join(analyze(read(a.file), a.score, a.rate_per_1k, a.biaya_per_klip)))


if __name__ == "__main__":
    main()
