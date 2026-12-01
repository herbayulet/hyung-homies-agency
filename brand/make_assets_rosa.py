"""Buat aset merek Rosa's House: foto profil dan sampul Facebook, dari kode, tanpa aset luar.

usage: python3 brand/make_assets_rosa.py
Output: brand/rosa-profil-1080.png dan brand/rosa-sampul-1640x856.png

Arah: poster cetak, satu keluarga satu rumah. Hijau tua dan cream sebagai inti,
satu aksen amber yang hanya muncul sebagai atap rumah: di sampul dipotong tepi
kanan, di profil jadi garis tipis di bawah monogram. Tanpa gradasi, tanpa grid,
tanpa tagline janji jadwal. Sampul hanya memuat nama dan latar, karena wajah
karakter tetap dipakai di foto profil terpisah.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

DEEP = (38, 48, 41)       # hijau tua, bukan hitam
CREAM = (241, 233, 216)   # kertas hangat
AMBER = (200, 144, 58)    # aksen tunggal
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
OUT = Path(__file__).resolve().parent






def _lebar(teks, font, d):
    box = d.textbbox((0, 0), teks, font=font)
    return box[2] - box[0]


def sampul():
    # Digambar 2x lalu diturunkan ke 851x315, ukuran unggah resmi Meta untuk
    # sampul Halaman. 1640x856 itu sampul Grup, bukan Halaman.
    s = 2
    w, h = 851 * s, 315 * s
    img = Image.new("RGB", (w, h), CREAM)
    d = ImageDraw.Draw(img)

    # Atap rumah amber terpotong tepi kanan: satu-satunya bentuk, bukan ilustrasi.
    d.polygon([(1620, 220), (1850, 480), (1290, 480)], fill=AMBER)

    font = ImageFont.truetype(SERIF, 116)
    x = 380  # jauh dari tepi kiri yang tertutup foto profil, rata kiri seperti Meta
    for baris, y in (("ROSA'S", 140), ("HOUSE", 266)):
        assert 40 <= y and y + 116 <= h - 40, f"{baris} keluar zona aman"
        assert x + _lebar(baris, font, d) < 1290, f"{baris} menabrak atap"
        d.text((x, y), baris, font=font, fill=DEEP)

    d.rectangle([384, 428, 634, 434], fill=DEEP)
    d.text((384, 452), "One family. One house.", font=ImageFont.truetype(SANS, 28), fill=DEEP)

    img.resize((851, 315), Image.LANCZOS).save(OUT / "rosa-sampul-851x315.png")
    return img


def profil():
    size = 1080
    img = Image.new("RGB", (size, size), DEEP)
    d = ImageDraw.Draw(img)

    font = ImageFont.truetype(SERIF, 400)
    gap = 36  # serif bold merapat tanpa jeda; dua huruf digambar terpisah
    huruf = [(d.textbbox((0, 0), t, font=font), t) for t in "RH"]
    total = sum(b[2] - b[0] for b, _ in huruf) + gap
    dasar = max(b[3] for b, _ in huruf)
    atas = min(b[1] for b, _ in huruf)
    x = (size - total) / 2
    for box, t in huruf:
        d.text((x - box[0], (size - (dasar - atas)) / 2 - atas - 30), t, font=font, fill=CREAM)
        x += box[2] - box[0] + gap

    garis = (size - (dasar - atas)) / 2 + dasar - 30 + 70
    d.rectangle([size / 2 - 110, garis, size / 2 + 110, garis + 6], fill=AMBER)

    img.save(OUT / "rosa-profil-1080.png")
    return img


if __name__ == "__main__":
    profil()
    sampul()
    assert Image.open(OUT / "rosa-profil-1080.png").size == (1080, 1080)
    assert Image.open(OUT / "rosa-sampul-851x315.png").size == (851, 315)
    print("rosa-profil-1080.png dan rosa-sampul-851x315.png dibuat")
