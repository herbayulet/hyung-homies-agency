"""Assemble the first Hyung Homies pilot from Canva assets.

usage: python3 scripts/studio_pilot_canva.py assets
       python3 scripts/studio_pilot_canva.py audio
       python3 scripts/studio_pilot_canva.py render
       python3 scripts/studio_pilot_canva.py all

Canva provides the character sheet and scene 1. This script only cuts, composites,
adds voice, captions, rain, and camera moves. Output is gitignored under jobs/studio/pilot.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PILOT = ROOT / "jobs" / "studio" / "pilot"
ART = PILOT / "art"
AUDIO = PILOT / "audio"
SCENES = PILOT / "scenes"
OUT = PILOT / "out"
EDGE = ROOT / ".venv" / "bin" / "edge-tts"
FONT_PATH = subprocess.check_output(
    ["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True
).strip()
CREAM = (242, 232, 213, 255)
INK = (28, 24, 22, 255)
RED = (200, 64, 46, 255)
TEAL = (47, 111, 115, 255)
BLUE = (157, 184, 201, 255)


def font(size):
    return ImageFont.truetype(FONT_PATH, size)


def run(cmd):
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode:
        raise SystemExit(f"FAILED: {' '.join(cmd)}\n{p.stderr[-2000:]}")
    return p.stdout


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=nw=1:nk=1", str(path)])
    return float(out.strip())


def make_scene2():
    img = Image.open(ART / "canva-scene-1.png").convert("RGBA")
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.polygon([(180, 1430), (340, 1430), (980, 1860), (420, 1860)], fill=(0, 0, 0, 120))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    img = Image.alpha_composite(img, shadow)
    d = ImageDraw.Draw(img)
    # queue rope
    d.line([(80, 1560), (1000, 1560)], fill=(180, 45, 40, 255), width=9)
    for x in (80, 1000):
        d.line([(x, 1500), (x, 1660)], fill=(180, 45, 40, 255), width=9)
    # queue sign on the shelter glass
    d.rounded_rectangle([610, 980, 900, 1080], radius=10, fill=(24, 28, 34, 220), outline=(230, 200, 150, 255), width=5)
    d.text((650, 1008), "QUEUE", font=font(44), fill=(230, 200, 150, 255))
    img.convert("RGB").save(ART / "scene2.png")


def make_scene3():
    src = Image.open(ART / "canva-scene-1.png").convert("RGB")
    bg = ImageOps.fit(src.crop((600, 160, 1080, 1500)), (1080, 1920), method=Image.LANCZOS)
    bg = bg.convert("RGBA")
    overlay = Image.new("RGBA", bg.size, (8, 20, 30, 150))
    bg = Image.alpha_composite(bg, overlay)
    # clerk behind the counter
    clerk = Image.open(ART / "canva-clerk.png").convert("RGBA")
    clerk.thumbnail((520, 1450), Image.LANCZOS)
    bg.alpha_composite(clerk, (210, 390))
    # counter covers the legs
    d = ImageDraw.Draw(bg)
    d.rectangle([0, 1370, 1080, 1920], fill=(64, 48, 38, 255))
    d.rectangle([0, 1370, 1080, 1415], fill=(120, 92, 66, 255))
    for x in range(40, 1080, 180):
        d.rectangle([x, 1470, x + 140, 1840], outline=(90, 70, 52, 255), width=4)
    d.rounded_rectangle([60, 1450, 300, 1550], radius=8, fill=CREAM, outline=INK, width=4)
    d.text((105, 1470), "NAME", font=font(40), fill=INK)
    # budi in front
    budi = Image.open(ART / "canva-budi.png").convert("RGBA")
    budi.thumbnail((420, 1180), Image.LANCZOS)
    bg.alpha_composite(budi, (690, 720))
    bg.convert("RGB").save(ART / "scene3.png")


def make_end_card():
    img = Image.new("RGB", (1080, 1920), (242, 232, 213))
    sheet = Image.open(ART / "canva-character-sheet.png").convert("RGB")
    sheet = sheet.resize((900, 900), Image.LANCZOS)
    img.paste(sheet, (90, 180))
    d = ImageDraw.Draw(img)
    d.text((80, 1170), "SMALL LIES", font=font(86), fill=INK)
    d.text((80, 1265), "MAKE LONG QUEUES.", font=font(86), fill=RED)
    d.rectangle([80, 1390, 420, 1398], fill=RED)
    d.text((80, 1450), "THE LAST HONEST QUEUE", font=font(36), fill=(90, 80, 70))
    d.text((80, 1710), "HYUNG HOMIES", font=font(62), fill=INK)
    d.text((84, 1785), "original animated shorts", font=font(32), fill=(90, 80, 70))
    img.save(ART / "scene4.png")


def assets():
    ART.mkdir(parents=True, exist_ok=True)
    for p in ("canva-character-sheet.png", "canva-scene-1.png", "canva-budi.png",
              "canva-sari.png", "canva-clerk.png"):
        if not (ART / p).exists():
            raise SystemExit(f"missing Canva asset: {p}")
    make_scene2()
    make_scene3()
    make_end_card()
    print(json.dumps({"assets": ["scene2.png", "scene3.png", "scene4.png"]}))


LINES = [
    ("budi", "en-US-GuyNeural", "-8%", 1.0, "This is the line for the 9:15."),
    ("sari", "en-US-JennyNeural", "+4%", 4.3, "There is no 9:15."),
    ("budi", "en-US-GuyNeural", "-8%", 9.0, "I was here first."),
    ("sari", "en-US-JennyNeural", "+4%", 11.5, "Then why is your shadow last?"),
    ("clerk", "en-GB-RyanNeural", "-10%", 20.8, "Name?"),
    ("budi", "en-US-GuyNeural", "-8%", 22.8, "I think you know."),
]


def tts():
    AUDIO.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, (who, voice, rate, start, text) in enumerate(LINES, 1):
        path = AUDIO / f"line-{i}.mp3"
        if not path.exists():
            run([str(EDGE), "--voice", voice, f"--rate={rate}", "--text", text, "--write-media", str(path)])
        rows.append({"who": who, "text": text, "start": start, "file": str(path), "duration": duration(path)})
    (AUDIO / "timeline.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(json.dumps(rows, indent=2))
    return rows


def captions(rows):
    starts = [row["start"] for row in rows]
    # keep dialogue inside its scene and at least 0.25s apart
    for i in range(1, len(rows)):
        prev_end = rows[i - 1]["start"] + rows[i - 1]["duration"]
        rows[i]["start"] = max(rows[i]["start"], prev_end + 0.45)
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Noto Sans,54,&H00FFFFFF,&H000000FF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,5,2,2,70,70,165,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    def ts(sec):
        h = int(sec // 3600); m = int(sec % 3600 // 60); s = sec % 60
        return f"{h}:{m:02d}:{s:05.2f}"
    body = []
    for row in rows:
        start = row["start"] - 0.12
        end = row["start"] + row["duration"] + 0.25
        who = row["who"].upper()
        text = f"{{\\fad(120,120)}}{who}: {row['text']}"
        body.append(f"Dialogue: 0,{ts(start)},{ts(end)},Default,,0,0,0,,{text}")
    (PILOT / "captions.ass").write_text(header + "\n".join(body) + "\n", encoding="utf-8")
    return rows


def audio(rows):
    cmd = ["ffmpeg", "-y"]
    for row in rows:
        cmd += ["-i", row["file"]]
    cmd += ["-f", "lavfi", "-t", "30", "-i", "anoisesrc=color=pink:amplitude=0.02:sample_rate=48000:duration=30",
            "-f", "lavfi", "-t", "30", "-i", "sine=frequency=55:sample_rate=48000:duration=30"]
    filters = []
    labels = []
    for i, row in enumerate(rows):
        delay = int(round(row["start"] * 1000))
        filters.append(f"[{i}:a]aresample=48000,adelay={delay}:all=1,volume=1.0[a{i}]")
        labels.append(f"[a{i}]")
    rain_idx = len(rows)
    drone_idx = rain_idx + 1
    filters.append(f"[{rain_idx}:a]highpass=f=700,lowpass=f=5000,volume=0.32[rain]")
    filters.append(f"[{drone_idx}:a]volume=0.035[drone]")
    labels += ["[rain]", "[drone]"]
    filt = ";".join(filters) + f";{''.join(labels)}amix=inputs={len(labels)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    cmd += ["-filter_complex", filt, "-map", "[a]", "-ar", "48000", "-ac", "2", str(AUDIO / "voice-mix.wav")]
    run(cmd)
    print(str(AUDIO / "voice-mix.wav"))


def render_segment(src, out, secs, zoom, x=None, y=None, extra=None):
    z = zoom
    x_expr = x or "iw/2-(iw/zoom/2)"
    y_expr = y or "ih/2-(ih/zoom/2)"
    vf = f"scale=1080:1920,zoompan=z='{z}':x='{x_expr}':y='{y_expr}':d=1:s=1080x1920:fps=30"
    if extra:
        vf += "," + extra
    run(["ffmpeg", "-y", "-loop", "1", "-i", str(src), "-t", str(secs), "-vf", vf,
         "-r", "30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-an", str(out)])


def render():
    SCENES.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    assets()
    rows = tts()
    rows = captions(rows)
    audio(rows)
    render_segment(ART / "canva-scene-1.png", SCENES / "scene1.mp4", 8,
                   "min(zoom+0.0007,1.08)")
    render_segment(ART / "scene2.png", SCENES / "scene2.mp4", 12,
                   "1.16", "min((iw-iw/zoom)*on/360,iw-iw/zoom)", None)
    render_segment(ART / "scene3.png", SCENES / "scene3.mp4", 7,
                   "min(zoom+0.0011,1.12)")
    render_segment(ART / "scene4.png", SCENES / "scene4.mp4", 3,
                   "min(zoom+0.0004,1.04)")
    listfile = SCENES / "list.txt"
    listfile.write_text("".join(f"file '{p.name}'\n" for p in
                                [SCENES / "scene1.mp4", SCENES / "scene2.mp4",
                                 SCENES / "scene3.mp4", SCENES / "scene4.mp4"]), encoding="utf-8")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(listfile),
         "-c", "copy", str(SCENES / "video-noaudio.mp4")])
    final = OUT / "the-last-honest-queue.mp4"
    run(["ffmpeg", "-y", "-i", str(SCENES / "video-noaudio.mp4"), "-i", str(AUDIO / "voice-mix.wav"),
         "-vf", f"subtitles={PILOT / 'captions.ass'}", "-map", "0:v", "-map", "1:a",
         "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
         "-shortest", str(final)])
    print(json.dumps({"video": str(final), "seconds": duration(final)}, indent=2))


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["assets", "audio", "render", "all"])
    a = ap.parse_args()
    if a.cmd in ("assets", "all"):
        assets()
    if a.cmd in ("audio", "all"):
        rows = tts(); captions(rows); audio(rows)
    if a.cmd in ("render", "all"):
        render()


if __name__ == "__main__":
    main()
