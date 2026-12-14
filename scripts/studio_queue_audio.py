#!/usr/bin/env python3
"""Voice and bed for the Remotion queue episode.

Writes studio/remotion/public/audio/mix.wav: six TTS lines placed on the
timeline plus rain and a low drone, mastered to -14 LUFS. Re-run when a line
changes. Needs .venv/bin/edge-tts and ffmpeg.
"""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "studio" / "remotion" / "public" / "audio"
EDGE = ROOT / ".venv" / "bin" / "edge-tts"

# (voice, rate, start seconds, text)
LINES = [
    ("en-US-GuyNeural", "-8%", 1.7, "This is the line for the 9:15."),
    ("en-US-JennyNeural", "+4%", 6.0, "There is no 9:15."),
    ("en-US-GuyNeural", "-8%", 11.4, "I was here first."),
    ("en-US-JennyNeural", "+4%", 15.2, "Then why is your shadow last?"),
    ("en-GB-RyanNeural", "-10%", 19.4, "Name?"),
    ("en-US-GuyNeural", "-8%", 21.6, "I think you know."),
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
    labels = []
    filters = []
    for i, row in enumerate(rows):
        delay = int(round(row["start"] * 1000))
        filters.append(f"[{i}:a]aresample=48000,adelay={delay}:all=1[a{i}]")
        labels.append(f"[a{i}]")
    rain_idx, drone_idx = len(rows), len(rows) + 1
    filters.append(f"[{rain_idx}:a]highpass=f=700,lowpass=f=5000,volume=0.32[rain]")
    filters.append(f"[{drone_idx}:a]volume=0.035[drone]")
    labels += ["[rain]", "[drone]"]
    filt = ";".join(filters) + f";{''.join(labels)}amix=inputs={len(labels)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    cmd += ["-filter_complex", filt, "-map", "[a]", "-ar", "48000", "-ac", "2", str(OUT / "mix.wav")]
    run(cmd)
    (OUT / "lines.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
