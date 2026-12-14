"""Layered cutout render for the Hyung Homies pilot.

Builds on the Canva scene 1 plate and Canva character sprites.
Creates queue and desk backgrounds from the same Canva texture, then
animates the sprites with FFmpeg overlays.
"""
import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PILOT = ROOT / "jobs" / "studio" / "pilot"
ART = PILOT / "art"
AUDIO = PILOT / "audio"
SCENES = PILOT / "scenes"
OUT = PILOT / "out"
FONT_PATH = subprocess.check_output(
    ["fc-match", "-f", "%{file}", "Noto Sans:bold"], text=True
).strip()
CREAM = (242, 232, 213, 255)
INK = (28, 24, 22, 255)
RED = (180, 45, 40, 255)


def font(size):
    from PIL import ImageFont
    return ImageFont.truetype(FONT_PATH, size)


def run(cmd):
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode:
        raise SystemExit(f"FAILED: {' '.join(cmd)}\n{p.stderr[-2500:]}")
    return p.stdout


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=nw=1:nk=1", str(path)])
    return float(out.strip())


def make_layers():
    base = Image.open(ART / "canva-scene-1.png").convert("RGB")
    base = ImageOps.fit(base.crop((620, 160, 1080, 1500)), (1080, 1920), method=Image.LANCZOS)
    blurred = base.filter(ImageFilter.GaussianBlur(18)).convert("RGBA")
    blurred = Image.alpha_composite(blurred, Image.new("RGBA", blurred.size, (5, 12, 20, 135)))

    # queue background
    q = blurred.copy()
    d = ImageDraw.Draw(q)
    d.polygon([(160, 1510), (330, 1510), (980, 1870), (390, 1870)], fill=(0, 0, 0, 150))
    d.line([(60, 1520), (1020, 1520)], fill=RED, width=9)
    for x in (60, 1020):
        d.line([(x, 1460), (x, 1620)], fill=RED, width=9)
    d.rounded_rectangle([70, 700, 370, 800], radius=10, fill=(24, 28, 34, 230),
                        outline=(230, 200, 150, 255), width=5)
    d.text((110, 728), "QUEUE", font=font(44), fill=(230, 200, 150, 255))
    q.convert("RGB").save(ART / "bg-queue.png")

    # desk background
    desk = blurred.copy()
    spot = Image.new("RGBA", desk.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(spot)
    sd.ellipse([80, 120, 760, 1400], fill=(230, 200, 150, 55))
    spot = spot.filter(ImageFilter.GaussianBlur(90))
    desk = Image.alpha_composite(desk, spot)
    desk.convert("RGB").save(ART / "bg-desk.png")

    # counter overlay
    counter = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    cd = ImageDraw.Draw(counter)
    cd.rectangle([0, 1370, 1080, 1920], fill=(64, 48, 38, 255))
    cd.rectangle([0, 1370, 1080, 1415], fill=(120, 92, 66, 255))
    for x in range(40, 1080, 180):
        cd.rectangle([x, 1470, x + 140, 1840], outline=(90, 70, 52, 255), width=4)
    cd.rounded_rectangle([60, 1450, 300, 1550], radius=8, fill=CREAM, outline=INK, width=4)
    cd.text((105, 1470), "NAME", font=font(40), fill=INK)
    counter.save(ART / "counter.png")

    # moving rain texture
    rain = Image.new("RGBA", (1080, 4000), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rain)
    for i in range(520):
        x = (i * 137) % 1080
        y = (i * 311) % 4000
        rd.line([(x, y), (x - 22, y + 70)], fill=(200, 220, 230, 55), width=2)
    rain.save(ART / "rain.png")
    print(json.dumps({"layers": ["bg-queue.png", "bg-desk.png", "counter.png", "rain.png"]}))


def scene1():
    run(["ffmpeg", "-y", "-loop", "1", "-i", str(ART / "canva-scene-1.png"),
         "-loop", "1", "-i", str(ART / "rain.png"), "-t", "8", "-filter_complex",
         "[0:v]scale=1080:1920,zoompan=z='min(zoom+0.0007,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30[bg];"
         "[1:v]format=rgba[rain];[bg][rain]overlay=x=0:y='-mod(t*420,2000)':eval=frame[v]",
         "-map", "[v]", "-r", "30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
         "-an", str(SCENES / "scene1.mp4")])


def scene2():
    run(["ffmpeg", "-y", "-loop", "1", "-i", str(ART / "bg-queue.png"),
         "-loop", "1", "-i", str(ART / "canva-budi.png"),
         "-loop", "1", "-i", str(ART / "canva-sari.png"),
         "-loop", "1", "-i", str(ART / "rain.png"), "-t", "12", "-filter_complex",
         "[0:v]scale=1080:1920,zoompan=z='1.04':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30[bg];"
         "[1:v]format=rgba,scale=-2:1000[bud];"
         "[2:v]format=rgba,scale=-2:1000[sari];"
         "[bg][sari]overlay=x=560:y='900+3*sin(2*PI*t/3.2)':eval=frame[tmp];"
         "[tmp][bud]overlay=x='if(lt(t,1.4),150,min(150+230*(t-1.4)/2,380))':y='900+3*sin(2*PI*t/3)':eval=frame[tmp2];"
         "[3:v]format=rgba[rain];[tmp2][rain]overlay=x=0:y='-mod(t*420,2000)':eval=frame[v]",
         "-map", "[v]", "-r", "30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
         "-an", str(SCENES / "scene2.mp4")])


def scene3():
    run(["ffmpeg", "-y", "-loop", "1", "-i", str(ART / "bg-desk.png"),
         "-loop", "1", "-i", str(ART / "canva-clerk.png"),
         "-loop", "1", "-i", str(ART / "counter.png"),
         "-loop", "1", "-i", str(ART / "canva-budi.png"),
         "-loop", "1", "-i", str(ART / "rain.png"), "-t", "7", "-filter_complex",
         "[0:v]scale=1080:1920,zoompan=z='min(zoom+0.0009,1.10)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30[bg];"
         "[1:v]format=rgba,scale=-2:1250,fade=in:st=0:d=0.8:alpha=1[clerk];"
         "[bg][clerk]overlay=x=240:y='380+2*sin(2*PI*t/4)':eval=frame[tmp];"
         "[2:v]format=rgba[counter];[tmp][counter]overlay=x=0:y=0[tmp2];"
         "[3:v]format=rgba,scale=-2:1180[bud];"
         "[tmp2][bud]overlay=x='if(lt(t,0.8),1200,max(680,1200-520*(t-0.8)/1.4))':y=700:eval=frame[tmp3];"
         "[4:v]format=rgba[rain];[tmp3][rain]overlay=x=0:y='-mod(t*420,2000)':eval=frame[v]",
         "-map", "[v]", "-r", "30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
         "-an", str(SCENES / "scene3.mp4")])


def scene4():
    run(["ffmpeg", "-y", "-loop", "1", "-i", str(ART / "scene4.png"), "-t", "3",
         "-vf", "scale=1080:1920,zoompan=z='min(zoom+0.0004,1.04)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30",
         "-r", "30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-an",
         str(SCENES / "scene4.mp4")])


def render():
    SCENES.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    make_layers()
    scene1(); scene2(); scene3(); scene4()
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


if __name__ == "__main__":
    render()
