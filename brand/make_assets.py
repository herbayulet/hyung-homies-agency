"""Buat aset merek: foto profil dan sampul Facebook, dari kode, tanpa aset luar.

usage: python3 brand/make_assets.py
Output: brand/profil-1080.png dan brand/sampul-1640x856.png

Arah: poster cetak Florida, bukan neon synthwave. Cream dan hitam sebagai inti,
satu aksen koral dipakai di dua tempat saja: matahari di sampul dan latar profil.
Tanpa gradasi, tanpa grid, tanpa tagline. Sampul hanya memuat nama dan latar
permainan, jadi tidak ada janji jadwal unggah yang harus ditepati.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

CREAM = (239, 230, 211)   # kertas, bukan putih
INK = (23, 19, 15)        # hitam hangat, kontras 16:1 di atas cream
CORAL = (226, 78, 42)     # aksen tunggal
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
OUT = Path(__file__).resolve().parent


def sampul():
    w, h = 1640, 856
    img = Image.new("RGB", (w, h), CREAM)
    d = ImageDraw.Draw(img)

    # Matahari koral terpotong tepi kanan: titik fokus, bukan pusat simetris.
    # y 610 dan r 300 tetap masuk area aman crop desktop (y 116 sampai 740).
    d.ellipse([1500 - 300, 610 - 300, 1500 + 300, 610 + 300], fill=CORAL)

    # Nama digeser ke kanan supaya tidak tertutup foto profil di pojok kiri bawah.
    font = ImageFont.truetype(SERIF, 158)
    d.text((430, 225), "HYUNG", font=font, fill=INK)
    d.text((430, 365), "HOMIES", font=font, fill=INK)

    # Satu garis pemisah lalu latar permainan. Bukan slogan, bukan janji.
    d.rectangle([434, 585, 734, 591], fill=INK)
    small = ImageFont.truetype(SANS, 38)
    d.text((434, 615), "Vice City, Leonida", font=small, fill=INK)

    img.save(OUT / "sampul-1640x856.png")


def profil():
    size = 1080
    img = Image.new("RGB", (size, size), CORAL)
    d = ImageDraw.Draw(img)

    # Monogram tanpa cincin dan tanpa gradasi. Koral membuatnya lepas dari sampul cream.
    font = ImageFont.truetype(SERIF, 470)
    box = d.textbbox((0, 0), "HH", font=font)
    w, h = box[2] - box[0], box[3] - box[1]
    d.text(((size - w) / 2 - box[0], (size - h) / 2 - box[1]), "HH", font=font, fill=CREAM)

    img.save(OUT / "profil-1080.png")


if __name__ == "__main__":
    profil()
    sampul()
    print("profil-1080.png dan sampul-1640x856.png dibuat")
