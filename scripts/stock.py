"""Siapkan gambar untuk Adobe Stock: cek syarat teknis dan buat CSV metadata.

usage:
  python3 -I scripts/stock.py check stock/paket-01-rumah.json stock/out
  python3 -I scripts/stock.py csv stock/paket-01-rumah.json stock/out [--out stock/stock.csv]
  python3 -I scripts/stock.py upscale stock/paket-01-rumah.json jobs/stock/out --out jobs/stock/besar
  python3 -I scripts/stock.py --selftest

Syarat yang dicek: JPEG, minimal 4 megapiksel (Adobe menolak di bawah itu), nama tanpa spasi.
Teks, logo, dan wajah tidak bisa dideteksi skrip. Itu tetap diperiksa mata sebelum unggah.
"""
import argparse, csv, json, sys
from pathlib import Path

MIN_PIXELS = 4_000_000
MAX_KEYWORDS = 49


def load_paket(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    ids = [x["id"] for x in data]
    if len(ids) != len(set(ids)):
        sys.exit("id ganda di paket")
    for x in data:
        if len(x["keywords"]) > MAX_KEYWORDS:
            sys.exit(f"{x['id']}: kata kunci {len(x['keywords'])}, maksimal {MAX_KEYWORDS}")
        if len(x["title"]) > 200:
            sys.exit(f"{x['id']}: judul lebih dari 200 karakter")
        if " " in x["id"]:
            sys.exit(f"{x['id']}: id tidak boleh ada spasi")
    return data


def jpeg_size(path):
    """Baca lebar dan tinggi dari penanda SOF, tanpa Pillow."""
    with open(path, "rb") as f:
        if f.read(2) != b"\xff\xd8":
            return None, "bukan JPEG"
        while True:
            b = f.read(1)
            if not b:
                return None, "penanda SOF tidak ditemukan"
            if b != b"\xff":
                continue
            marker = f.read(1)
            while marker == b"\xff":
                marker = f.read(1)
            if not marker:
                return None, "berkas terpotong"
            m = marker[0]
            if m in (0xD8, 0xD9) or 0xD0 <= m <= 0xD7:
                continue
            raw = f.read(2)
            if len(raw) < 2:
                return None, "berkas terpotong"
            length = int.from_bytes(raw, "big")
            if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                     0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                data = f.read(5)
                if len(data) < 5:
                    return None, "berkas terpotong"
                h = int.from_bytes(data[1:3], "big")
                w = int.from_bytes(data[3:5], "big")
                return (w, h), ""
            f.seek(length - 2, 1)


def inspect(path):
    w, h = 0, 0
    size, err = jpeg_size(path)
    if err:
        return None, err
    w, h = size
    if w * h < MIN_PIXELS:
        return None, f"{w}x{h} = {w*h/1e6:.1f} MP, minimal 4 MP. Buat ulang dengan ukuran lebih besar"
    return (w, h), ""


def check(paket, folder):
    rows, bad = [], []
    for item in paket:
        p = Path(folder) / f"{item['id']}.jpg"
        if not p.exists():
            bad.append((item["id"], "berkas tidak ada"))
            continue
        size, err = inspect(p)
        if err:
            bad.append((item["id"], err))
            continue
        rows.append((item, p, size))
    return rows, bad


def upscale(src, dst, target=MIN_PIXELS):
    """Perbesar dengan Lanczos sampai melewati 4 MP. Bukan penambah detail, hanya penuhi syarat."""
    import shutil, subprocess
    ff = shutil.which("ffmpeg") or sys.exit("ffmpeg tidak ditemukan")
    size, err = jpeg_size(src)
    if err:
        return None, err
    w, h = size
    k = (target / (w * h)) ** 0.5
    if k <= 1:
        shutil.copy(src, dst)
        return (w, h), ""
    nw, nh = int(w * k) + 1, int(h * k) + 1
    subprocess.run([ff, "-v", "error", "-y", "-i", str(src), "-vf",
                    f"scale={nw}:{nh}:flags=lanczos", "-q:v", "2", str(dst)], check=True)
    return (nw, nh), ""


def write_csv(rows, out):
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Filename", "Title", "Keywords", "Category", "Generative AI"])
        for item, p, _ in rows:
            w.writerow([p.name, item["title"], ", ".join(item["keywords"]), item.get("category", "Buildings and Architecture"), "Yes"])
    return out


def selftest():
    import shutil, tempfile, subprocess
    paket = [{"id": "a", "title": "Old house at dusk", "prompt": "", "keywords": ["house", "dusk"]}]
    ff = shutil.which("ffmpeg")
    if not ff:
        sys.exit("selftest butuh ffmpeg")
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        subprocess.run([ff, "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=gray:s=2400x1800",
                        "-frames:v", "1", str(d / "a.jpg")], check=True)
        rows, bad = check(paket, d)
        assert rows and not bad, bad
        out = write_csv(rows, d / "s.csv")
        text = out.read_text(encoding="utf-8")
        assert "a.jpg" in text and "Yes" in text, text
        subprocess.run([ff, "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=gray:s=800x600",
                        "-frames:v", "1", str(d / "b.jpg")], check=True)
        bad2 = check([{"id": "b", "title": "x", "keywords": []}], d)[1]
        assert bad2 and "minimal 4 MP" in bad2[0][1], bad2
        subprocess.run([ff, "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=gray:s=1000x800",
                        "-frames:v", "1", str(d / "c.jpg")], check=True)
        size, err = upscale(d / "c.jpg", d / "c-besar.jpg")
        assert not err and size[0] * size[1] >= MIN_PIXELS, (size, err)
    print("selftest lulus")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?")
    ap.add_argument("paket", nargs="?")
    ap.add_argument("folder", nargs="?")
    ap.add_argument("--out", default="stock/stock.csv")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.cmd not in ("check", "csv", "upscale") or not a.paket or not a.folder:
        sys.exit(__doc__)
    if a.cmd == "upscale":
        out_dir = Path(a.out) if a.out != "stock/stock.csv" else Path(a.folder) / "besar"
        out_dir.mkdir(parents=True, exist_ok=True)
        n = 0
        for item in load_paket(a.paket):
            src = Path(a.folder) / f"{item['id']}.jpg"
            if not src.exists():
                print(f"lewat {item['id']}  tidak ada")
                continue
            size, err = upscale(src, out_dir / src.name)
            if err:
                print(f"tolak {item['id']}  {err}")
                continue
            print(f"ok    {item['id']}  {size[0]}x{size[1]}  -> {out_dir / src.name}")
            n += 1
        print(f"\n{n} gambar diperbesar ke {out_dir}")
        return

    rows, bad = check(load_paket(a.paket), a.folder)
    for x in rows:
        print(f"ok   {x[0]['id']}  {x[2][0]}x{x[2][1]}")
    for x in bad:
        print(f"tolak {x[0]}  {x[1]}")
    print(f"\n{len(rows)} siap, {len(bad)} bermasalah")
    if a.cmd == "csv" and rows:
        print("CSV:", write_csv(rows, a.out))
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
