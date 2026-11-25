"""Buat aset merek: foto profil dan sampul Facebook, dari kode, tanpa aset luar.

usage: python3 brand/make_assets.py
Output: brand/profil-1080.png dan brand/sampul-1640x856.png
Tanpa teks bergantung font AI: semua huruf digambar langsung, jadi tidak ada salah eja.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BG = (11, 10, 18)
WHITE = (245, 244, 250)
CYAN = (34, 226, 255)
MAGENTA = (255, 46, 136)
ORANGE = (255, 138, 46)
FONT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
OUT = Path(__file__).resolve().parent


def lerp(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def tracking(draw, xy, text, font, fill, space=0, align="left"):
    """Gambar teks per huruf supaya jarak antar huruf bisa diatur."""
    widths = [draw.textlength(c, font=font) for c in text]
    total = sum(widths) + space * (len(text) - 1)
    x, y = xy
    if align == "center":
        x -= total / 2
    for c, w in zip(text, widths):
        draw.text((x, y), c, font=font, fill=fill)
        x += w + space
    return total


def profil():
    size = 1080
    img = Image.new("RGB", (size, size), BG)
    d = ImageDraw.Draw(img)
    # cincin neon tipis
    d.rounded_rectangle([40, 40, size - 40, size - 40], radius=120, outline=(30, 28, 44), width=6)
    font = ImageFont.truetype(FONT, 430)
    box = d.textbbox((0, 0), "HH", font=font)
    w, h = box[2] - box[0], box[3] - box[1]
    d.text(((size - w) / 2 - box[0], (size - h) / 2 - box[1] - 30), "HH", font=font, fill=WHITE)
    # garis gradasi magenta ke cyan
    y = size // 2 + 195
    for i in range(400):
        d.line([(size / 2 - 200 + i, y), (size / 2 - 200 + i, y + 14)], fill=lerp(MAGENTA, CYAN, i / 399))
    img.save(OUT / "profil-1080.png")


def sampul():
    w, h = 1640, 856
    img = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(img)

    # matahari bergaris, digambar dari pita warna
    cx, cy, r = 1230, 700, 300
    for i in range(r, 0, -3):
        t = 1 - i / r
        band = lerp(MAGENTA, ORANGE, t)
        d.ellipse([cx - i, cy - i, cx + i, cy + i], fill=band)
    # potong bagian bawah matahari dengan warna latar supaya jadi setengah lingkaran
    d.rectangle([cx - r - 2, cy, cx + r + 2, cy + r + 4], fill=BG)

    # garis horizon dan grid perspektif
    d.line([(0, cy), (w, cy)], fill=(60, 40, 90), width=3)
    for i in range(1, 9):
        x = w / 2 + (i * 210)
        d.line([(w / 2, cy), (x, h)], fill=(40, 90, 120), width=2)
        d.line([(w / 2, cy), (w - x, h)], fill=(40, 90, 120), width=2)
    for i in range(1, 7):
        yy = cy + (h - cy) * (i / 7) ** 1.7
        d.line([(0, yy), (w, yy)], fill=(40, 90, 120), width=2)

    # teks merek di sisi kiri, dalam area aman tampilan ponsel
    big = ImageFont.truetype(FONT, 132)
    small = ImageFont.truetype(FONT, 34)
    tracking(d, (150, 235), "HYUNG", big, WHITE, space=6)
    tracking(d, (150, 367), "HOMIES", big, WHITE, space=6)
    d.rectangle([150, 545, 430, 553], fill=CYAN)
    tracking(d, (150, 578), "GTA VI CLIPS", small, CYAN, space=10)
    tracking(d, (150, 628), "NEW CLIP EVERY DAY", small, (150, 145, 170), space=6)

    img.save(OUT / "sampul-1640x856.png")


if __name__ == "__main__":
    profil()
    sampul()
    print("profil-1080.png dan sampul-1640x856.png dibuat")
