"""Pilot renderer for the first Hyung Homies short.

usage: python3 scripts/studio_pilot.py art
       python3 scripts/studio_pilot.py audio
       python3 scripts/studio_pilot.py render
       python3 scripts/studio_pilot.py all

Art uses Pillow from the system Python. Voice uses edge-tts from .venv.
Output stays in jobs/studio/pilot/ which is gitignored.
"""
import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "jobs" / "studio" / "pilot"
ART = OUT / "art"
AUDIO = OUT / "audio"
SCENES = OUT / "scenes"
S = 2
CW, CH = 600, 1000
BW, BH = 1080, 1920

INK = (28, 24, 22, 255)
CREAM = (242, 232, 213, 255)
RED = (200, 64, 46, 255)
RED_DARK = (130, 38, 30, 255)
YELLOW = (232, 178, 58, 255)
TEAL = (47, 111, 115, 255)
BLUE = (157, 184, 201, 255)
SKIN = (224, 180, 140, 255)
SKIN_DARK = (188, 142, 104, 255)
HAIR = (43, 30, 26, 255)
GREY = (112, 105, 96, 255)
NIGHT = (11, 16, 32, 255)
NIGHT2 = (27, 42, 58, 255)
WET = (38, 55, 66, 255)


def font(size):
    path = subprocess.check_output(
        ["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True
    ).strip()
    return ImageFont.truetype(path, int(size * S))


def canvas(w, h):
    return Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))


def draw_canvas(img):
    return ImageDraw.Draw(img)


def p(v):
    return int(v * S)


def rect(d, box, fill, outline=INK, width=6, radius=12):
    d.rounded_rectangle([p(v) for v in box], radius=p(radius), fill=fill, outline=outline, width=p(width))


def ellipse(d, box, fill, outline=INK, width=6):
    d.ellipse([p(v) for v in box], fill=fill, outline=outline, width=p(width))


def poly(d, pts, fill, outline=INK, width=6):
    d.polygon([(p(x), p(y)) for x, y in pts], fill=fill, outline=outline, width=p(width))


def line(d, pts, fill=INK, width=6):
    d.line([(p(x), p(y)) for x, y in pts], fill=fill, width=p(width), joint="curve")


def face(d, cx, cy, mood="neutral", skin=SKIN, hair=HAIR, sharp=False):
    ellipse(d, (cx - 92, cy - 104, cx + 92, cy + 100), skin)
    # hair cap
    d.pieslice([p(cx - 96), p(cy - 112), p(cx + 96), p(cy + 44)], 180, 360, fill=hair, outline=INK, width=p(6))
    if sharp:
        line(d, [(cx - 66, cy - 18), (cx - 20, cy - 30)], INK, 6)
        line(d, [(cx + 20, cy - 30), (cx + 66, cy - 18)], INK, 6)
    # eyes
    eye_y = cy - 12
    for ex in (cx - 36, cx + 36):
        ellipse(d, (ex - 22, eye_y - 18, ex + 22, eye_y + 18), CREAM, INK, 5)
        if mood == "surprised":
            ellipse(d, (ex - 10, eye_y - 10, ex + 10, eye_y + 10), INK, INK, 3)
        else:
            ellipse(d, (ex - 12, eye_y - 8, ex + 12, eye_y + 8), INK, INK, 2)
    # eyebags
    line(d, [(cx - 58, cy + 14), (cx - 18, cy + 22)], SKIN_DARK, 4)
    line(d, [(cx + 18, cy + 22), (cx + 58, cy + 14)], SKIN_DARK, 4)
    # nose
    line(d, [(cx, cy + 18), (cx - 8, cy + 42), (cx + 6, cy + 44)], INK, 5)
    # mouth
    if mood == "talk":
        ellipse(d, (cx - 24, cy + 58, cx + 24, cy + 94), (70, 30, 28, 255), INK, 4)
        ellipse(d, (cx - 12, cy + 78, cx + 12, cy + 92), (190, 90, 80, 255), None, 0)
    elif mood == "surprised":
        ellipse(d, (cx - 14, cy + 62, cx + 14, cy + 92), (70, 30, 28, 255), INK, 4)
    else:
        line(d, [(cx - 22, cy + 70), (cx + 22, cy + 70)], INK, 5)


def budi(mood="neutral"):
    img = canvas(CW, CH)
    d = draw_canvas(img)
    # legs
    rect(d, (232, 690, 292, 900), GREY, INK, 6, 18)
    rect(d, (308, 690, 368, 900), GREY, INK, 6, 18)
    ellipse(d, (210, 860, 300, 920), INK, INK, 2)
    ellipse(d, (300, 860, 390, 920), INK, INK, 2)
    # hoodie
    poly(d, [(206, 330), (394, 330), (430, 700), (170, 700)], RED)
    # hood behind neck
    d.pieslice([p(200), p(300), p(400), p(430)], 180, 360, fill=RED_DARK, outline=INK, width=p(6))
    # sleeves
    poly(d, [(206, 340), (150, 380), (126, 640), (196, 640)], RED)
    poly(d, [(394, 340), (450, 380), (474, 640), (404, 640)], RED)
    ellipse(d, (116, 610, 206, 680), SKIN, INK, 6)
    ellipse(d, (394, 610, 484, 680), SKIN, INK, 6)
    # neck
    rect(d, (266, 286, 334, 350), SKIN, INK, 6, 12)
    # head
    face(d, 300, 210, mood, SKIN, HAIR)
    # hood string
    line(d, [(270, 360), (270, 430)], CREAM, 5)
    line(d, [(330, 360), (330, 430)], CREAM, 5)
    # pocket
    line(d, [(240, 600), (360, 600)], RED_DARK, 5)
    return img.resize((CW, CH), Image.LANCZOS)


def sari(mood="neutral"):
    img = canvas(CW, CH)
    d = draw_canvas(img)
    # boots
    rect(d, (238, 800, 294, 930), TEAL, INK, 6, 12)
    rect(d, (306, 800, 362, 930), TEAL, INK, 6, 12)
    ellipse(d, (222, 890, 306, 944), INK, INK, 2)
    ellipse(d, (294, 890, 378, 944), INK, INK, 2)
    # raincoat
    poly(d, [(208, 330), (392, 330), (430, 810), (170, 810)], YELLOW)
    # coat opening
    line(d, [(300, 340), (300, 800)], INK, 5)
    for y in (420, 520, 620, 720):
        ellipse(d, (288, y, 312, y + 24), INK, INK, 2)
    # hood
    d.pieslice([p(190), p(250), p(410), p(450)], 180, 360, fill=YELLOW, outline=INK, width=p(6))
    # sleeves
    poly(d, [(208, 340), (152, 380), (128, 650), (198, 650)], YELLOW)
    poly(d, [(392, 340), (448, 380), (472, 650), (402, 650)], YELLOW)
    ellipse(d, (118, 620, 208, 690), SKIN, INK, 6)
    ellipse(d, (392, 620, 482, 690), SKIN, INK, 6)
    # neck
    rect(d, (268, 286, 332, 350), SKIN_DARK, INK, 6, 12)
    # head with bob hair
    ellipse(d, (208, 106, 392, 314), HAIR, INK, 6)
    face(d, 300, 212, mood, SKIN, HAIR, sharp=True)
    # bob sides
    for x in (196, 404):
        d.rounded_rectangle([p(x - 18), p(190), p(x + 18), p(310)], radius=p(18), fill=HAIR, outline=INK, width=p(6))
    # scarf
    rect(d, (240, 315, 360, 360), TEAL, INK, 5, 10)
    return img.resize((CW, CH), Image.LANCZOS)


def clerk(mood="neutral"):
    img = canvas(CW, CH)
    d = draw_canvas(img)
    # shoes
    rect(d, (240, 840, 294, 930), INK, INK, 4, 8)
    rect(d, (306, 840, 360, 930), INK, INK, 4, 8)
    # uniform
    poly(d, [(214, 340), (386, 340), (420, 830), (180, 830)], BLUE)
    # shirt + tie
    poly(d, [(270, 340), (330, 340), (300, 520)], CREAM)
    poly(d, [(294, 360), (306, 360), (312, 540), (300, 570), (288, 540)], RED_DARK)
    # clipboard
    rect(d, (360, 520, 470, 700), CREAM, INK, 5, 8)
    line(d, [(382, 560), (448, 560)], INK, 4)
    line(d, [(382, 596), (448, 596)], INK, 4)
    line(d, [(382, 632), (430, 632)], INK, 4)
    # arms
    poly(d, [(214, 350), (160, 390), (146, 650), (208, 650)], BLUE)
    poly(d, [(386, 350), (440, 390), (454, 540), (392, 540)], BLUE)
    ellipse(d, (136, 620, 218, 690), (214, 202, 190, 255), INK, 6)
    # neck
    rect(d, (270, 286, 330, 350), (214, 202, 190, 255), INK, 6, 12)
    # head, slick hair
    face(d, 300, 210, mood, (214, 202, 190, 255), HAIR)
    # slick hair lines
    line(d, [(230, 120), (300, 100), (370, 120)], INK, 5)
    # tired smile
    line(d, [(270, 268), (300, 278), (330, 268)], INK, 5)
    return img.resize((CW, CH), Image.LANCZOS)


def character_sheet():
    W, H = 1800, 1300
    img = Image.new("RGB", (W, H), (242, 232, 213))
    d = ImageDraw.Draw(img)
    title_font = ImageFont.truetype(
        subprocess.check_output(["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True).strip(), 54
    )
    small = ImageFont.truetype(
        subprocess.check_output(["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True).strip(), 26
    )
    d.text((60, 40), "HYUNG HOMIES / CHARACTER BIBLE 01", fill=(28, 24, 22), font=title_font)
    d.text((60, 110), "The Last Honest Queue. Flat 2D, thick ink, limited palette.", fill=(90, 80, 70), font=small)
    chars = [("BUDI", budi), ("SARI", sari), ("CLERK", clerk)]
    moods = [("neutral", "NEUTRAL"), ("talk", "TALK"), ("surprised", "SURPRISED")]
    for col, (name, fn) in enumerate(chars):
        x = 70 + col * 580
        d.text((x, 180), name, fill=(28, 24, 22), font=title_font)
        for row, (mood, label) in enumerate(moods):
            img.paste(fn(mood), (x + 40, 250 + row * 310), fn(mood))
            d.text((x + 40, 250 + row * 310 + 250), label, fill=(90, 80, 70), font=small)
    # palette
    palette = [("INK", (28, 24, 22)), ("CREAM", (242, 232, 213)), ("RED", (200, 64, 46)),
               ("YELLOW", (232, 178, 58)), ("TEAL", (47, 111, 115)), ("BLUE", (157, 184, 201))]
    d.text((70, 1200), "PALETTE", fill=(28, 24, 22), font=small)
    for i, (name, color) in enumerate(palette):
        x = 190 + i * 190
        d.rectangle([x, 1190, x + 70, 1260], fill=color)
        d.text((x, 1262), name, fill=(90, 80, 70), font=small)
    ART.mkdir(parents=True, exist_ok=True)
    img.save(ART / "character-sheet.png")


def gradient(w, h, top, bottom):
    img = Image.new("RGB", (w, h), top)
    d = ImageDraw.Draw(img)
    for y in range(h):
        k = y / max(1, h - 1)
        color = tuple(int(top[i] * (1 - k) + bottom[i] * k) for i in range(3))
        d.line([(0, y), (w, y)], fill=color)
    return img


def bg_busstop():
    img = gradient(BW, BH, (8, 12, 26), (36, 56, 70)).convert("RGBA")
    d = ImageDraw.Draw(img)
    # sidewalk
    d.rectangle([0, 1420, BW, BH], fill=(42, 48, 52))
    d.rectangle([0, 1420, BW, 1450], fill=(70, 78, 80))
    # wet reflections
    for x in range(0, BW, 90):
        d.line([(x, 1480), (x + 30, 1900)], fill=(60, 82, 92, 120), width=6)
    # shelter
    d.rectangle([90, 640, 990, 700], fill=(24, 28, 34))
    d.rectangle([120, 700, 160, 1450], fill=(30, 36, 44))
    d.rectangle([920, 700, 960, 1450], fill=(30, 36, 44))
    d.rectangle([130, 780, 360, 1200], fill=(70, 90, 100, 70))
    # bus sign
    d.rounded_rectangle([680, 760, 950, 900], radius=12, fill=(24, 28, 34), outline=(230, 200, 150), width=6)
    d.text((710, 790), "9:15", fill=(230, 200, 150), font=ImageFont.truetype(
        subprocess.check_output(["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True).strip(), 64))
    d.text((710, 855), "NIGHT BUS", fill=(180, 160, 130), font=ImageFont.truetype(
        subprocess.check_output(["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True).strip(), 24))
    # clock with no hands
    d.ellipse([760, 940, 880, 1060], outline=(230, 200, 150), width=6)
    d.ellipse([814, 994, 826, 1006], fill=(230, 200, 150))
    # queue rope
    d.line([(120, 1320), (980, 1320)], fill=(150, 40, 36), width=8)
    for x in (120, 980):
        d.line([(x, 1320), (x, 1450)], fill=(150, 40, 36), width=8)
    # puddle
    d.ellipse([60, 1600, 480, 1760], fill=(45, 72, 82, 160))
    return img


def bg_queue():
    img = gradient(BW, BH, (10, 14, 28), (30, 44, 52)).convert("RGBA")
    d = ImageDraw.Draw(img)
    # tiled floor
    for y in range(900, BH, 120):
        d.line([(0, y), (BW, y)], fill=(45, 55, 58), width=3)
    for x in range(-200, BW, 160):
        d.line([(x, 900), (x + 260, BH)], fill=(45, 55, 58), width=3)
    # wall
    d.rectangle([0, 0, BW, 900], fill=(28, 34, 42))
    d.rectangle([0, 860, BW, 900], fill=(60, 64, 64))
    # queue sign
    d.rounded_rectangle([330, 140, 750, 290], radius=10, fill=(24, 28, 34), outline=(230, 200, 150), width=6)
    d.text((410, 180), "QUEUE", fill=(230, 200, 150), font=ImageFont.truetype(
        subprocess.check_output(["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True).strip(), 64))
    # rope line
    d.line([(80, 1080), (1000, 1080)], fill=(150, 40, 36), width=9)
    for x in (80, 1000):
        d.line([(x, 1080), (x, 1200)], fill=(150, 40, 36), width=9)
    # long shadow on floor
    d.polygon([(420, 1500), (760, 1500), (980, 1820), (260, 1820)], fill=(8, 10, 14, 120))
    # exit sign
    d.rounded_rectangle([840, 520, 990, 600], radius=8, fill=(20, 60, 50), outline=(80, 200, 170), width=4)
    d.text((870, 545), "EXIT", fill=(80, 200, 170), font=ImageFont.truetype(
        subprocess.check_output(["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True).strip(), 28))
    return img


def bg_desk():
    img = gradient(BW, BH, (8, 12, 22), (28, 36, 44)).convert("RGBA")
    d = ImageDraw.Draw(img)
    # wall and counter
    d.rectangle([0, 0, BW, 1050], fill=(30, 36, 42))
    d.rectangle([0, 1050, BW, 1500], fill=(70, 58, 46))
    d.rectangle([0, 1020, BW, 1050], fill=(120, 96, 70))
    # hanging lamp
    d.line([(540, 0), (540, 260)], fill=(20, 20, 20), width=8)
    d.polygon([(440, 300), (640, 300), (600, 380), (480, 380)], fill=(230, 200, 150), outline=(20, 20, 20))
    d.ellipse([420, 360, 660, 520], fill=(230, 200, 150, 40))
    # mirror
    d.rounded_rectangle([700, 420, 980, 860], radius=20, fill=(60, 80, 90), outline=(20, 20, 20), width=8)
    d.rounded_rectangle([730, 450, 950, 830], radius=12, fill=(80, 110, 120), outline=(120, 140, 140), width=4)
    # clipboard on counter
    d.rounded_rectangle([170, 1110, 390, 1400], radius=10, fill=(242, 232, 213), outline=INK, width=5)
    d.line([(200, 1170), (360, 1170)], fill=INK, width=4)
    d.line([(200, 1220), (360, 1220)], fill=INK, width=4)
    d.line([(200, 1270), (320, 1270)], fill=INK, width=4)
    # stamp
    d.rectangle([430, 1220, 520, 1320], fill=(150, 40, 36), outline=INK, width=4)
    # floor
    d.rectangle([0, 1500, BW, BH], fill=(38, 42, 44))
    return img


def bg_end():
    img = Image.new("RGB", (BW, BH), (242, 232, 213))
    d = ImageDraw.Draw(img)
    title = ImageFont.truetype(
        subprocess.check_output(["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True).strip(), 78)
    body = ImageFont.truetype(
        subprocess.check_output(["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True).strip(), 46)
    d.text((80, 520), "SMALL LIES", fill=(28, 24, 22), font=title)
    d.text((80, 620), "MAKE LONG QUEUES.", fill=(200, 64, 46), font=title)
    d.text((80, 800), "THE LAST HONEST QUEUE", fill=(90, 80, 70), font=body)
    d.rectangle([80, 900, 420, 908], fill=(200, 64, 46))
    d.text((80, 1540), "HYUNG HOMIES", fill=(28, 24, 22), font=title)
    d.text((84, 1640), "original animated shorts", fill=(90, 80, 70), font=body)
    return img.convert("RGBA")


def rain_layer():
    img = Image.new("RGBA", (BW, 5000), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i in range(420):
        x = (i * 137) % BW
        y = (i * 311) % 5000
        length = 40 + (i % 5) * 18
        d.line([(x, y), (x - 18, y + length)], fill=(200, 220, 230, 70), width=2)
    ART.mkdir(parents=True, exist_ok=True)
    img.save(ART / "rain.png")


def storyboard():
    img = Image.new("RGB", (1800, 1100), (242, 232, 213))
    d = ImageDraw.Draw(img)
    title = ImageFont.truetype(
        subprocess.check_output(["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True).strip(), 48)
    small = ImageFont.truetype(
        subprocess.check_output(["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True).strip(), 24)
    d.text((50, 30), "STORYBOARD / THE LAST HONEST QUEUE", fill=(28, 24, 22), font=title)
    scenes = [
        (bg_busstop(), "1. NIGHT BUS STOP", "Budi: This is the line for the 9:15.\nSari: There is no 9:15."),
        (bg_queue(), "2. THE QUEUE", "Budi: I was here first.\nSari: Then why is your shadow last?"),
        (bg_desk(), "3. THE CLERK", "Clerk: Name?\nBudi: I think you know."),
    ]
    for i, (img_scene, label, text) in enumerate(scenes):
        thumb = img_scene.resize((520, 924), Image.LANCZOS)
        x = 50 + i * 580
        img.paste(thumb, (x, 150))
        d.text((x, 1090), label, fill=(28, 24, 22), font=small)
    ART.mkdir(parents=True, exist_ok=True)
    img.save(ART / "storyboard.png")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["art"])
    args = ap.parse_args()
    if args.cmd == "art":
        ART.mkdir(parents=True, exist_ok=True)
        for name, fn in [("budi", budi), ("sari", sari), ("clerk", clerk)]:
            for mood in ("neutral", "talk", "surprised"):
                fn(mood).save(ART / f"{name}-{mood}.png")
        character_sheet()
        bg_busstop().convert("RGB").save(ART / "bg-busstop.png")
        bg_queue().convert("RGB").save(ART / "bg-queue.png")
        bg_desk().convert("RGB").save(ART / "bg-desk.png")
        bg_end().convert("RGB").save(ART / "bg-end.png")
        rain_layer()
        storyboard()
        print(json.dumps({"art": str(ART), "files": sorted(p.name for p in ART.iterdir())}, indent=2))


if __name__ == "__main__":
    main()
