#!/usr/bin/env python3
"""Voice, rain and bus SFX for the Duitnya Jatuh motion comic.

Writes studio/remotion/public/audio/v3/mix.wav, 30 seconds, -14 LUFS.
Indonesian voices via edge-tts. Re-run after changing a line or a cue.
"""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "studio" / "remotion" / "public" / "audio" / "v3"
EDGE = ROOT / ".venv" / "bin" / "edge-tts"

# (voice, rate, start seconds, text)
LINES = [
    ("id-ID-GadisNeural", "+2%", 8.6, "Mas, duitnya jatuh."),
    ("id-ID-ArdiNeural", "-4%", 12.9, "Hah?"),
    ("id-ID-GadisNeural", "+2%", 19.4, "Gampang."),
    ("id-ID-ArdiNeural", "-4%", 22.2, "Duitnya nggak jatuh."),
    ("id-ID-ArdiNeural", "-4%", 25.2, "Karcis?"),
]

# (name, lavfi source, filter chain, delay ms)
SFX = [
    ("engine", "sine=frequency=42:sample_rate=48000:duration=12", "volume=0.06,afade=t=out:st=10:d=2", 4500),
    ("engine2", "sine=frequency=84:sample_rate=48000:duration=12", "volume=0.02,afade=t=out:st=10:d=2", 4500),
    ("brake", "anoisesrc=color=white:sample_rate=48000:duration=1.6", "highpass=f=2000,volume=0.10,afade=t=out:st=0.7:d=0.9", 6200),
    ("dooropen", "anoisesrc=color=white:sample_rate=48000:duration=1.0", "highpass=f=2400,volume=0.06,afade=t=out:st=0.3:d=0.7", 9300),
    ("doorclose", "anoisesrc=color=white:sample_rate=48000:duration=0.5", "lowpass=f=900,volume=0.16,afade=t=out:st=0.15:d=0.35", 12150),
    ("coin", "sine=frequency=2900:sample_rate=48000:duration=0.18", "volume=0.16,aecho=0.8:0.5:90:0.35", 16300),
    ("hum", "sine=frequency=60:sample_rate=48000:duration=8", "volume=0.03", 19000),
]


def run(cmd):
    subprocess.run(cmd, check=True)


def duration(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)]
    )
    return float(out.strip())


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, (voice, rate, start, text) in enumerate(LINES, 1):
        path = OUT / f"line-{i}.mp3"
        if not path.exists():
            run([str(EDGE), "--voice", voice, f"--rate={rate}", "--text", text, "--write-media", str(path)])
        rows.append({"start": start, "file": str(path), "duration": round(duration(path), 2), "text": text})

    cmd = ["ffmpeg", "-y"]
    for row in rows:
        cmd += ["-i", row["file"]]
    cmd += [
        "-f", "lavfi", "-t", "30", "-i", "anoisesrc=color=pink:amplitude=0.02:sample_rate=48000:duration=30",
        "-f", "lavfi", "-t", "30", "-i", "sine=frequency=55:sample_rate=48000:duration=30",
    ]
    filters = []
    labels = []
    for i, row in enumerate(rows):
        delay = int(round(row["start"] * 1000))
        filters.append(f"[{i}:a]aresample=48000,adelay={delay}:all=1[a{i}]")
        labels.append(f"[a{i}]")
    n = len(rows)
    filters.append(f"[{n}:a]highpass=f=500,lowpass=f=6000,volume=0.35[rain]")
    filters.append(f"[{n + 1}:a]volume=0.025[drone]")
    labels += ["[rain]", "[drone]"]
    for k, (name, src, chain, delay) in enumerate(SFX):
        filters.append(f"[{n + 2 + k}:a]aresample=48000,{chain},adelay={delay}:all=1[{name}]")
        labels.append(f"[{name}]")
        cmd += ["-f", "lavfi", "-t", "30", "-i", src]
    filt = ";".join(filters) + f";{''.join(labels)}amix=inputs={len(labels)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    cmd += ["-filter_complex", filt, "-map", "[a]", "-ar", "48000", "-ac", "2", str(OUT / "mix.wav")]
    run(cmd)
    (OUT / "lines.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
