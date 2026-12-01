"""Rakit episode drama dari klip Flow menjadi satu video 1080x1920.

Klip dari Google Flow diunduh manual ke <dir>/shots/, dinamai urut: 01.mp4, 02.mp4, dst.
Skrip ini menormalkan ukuran tiap shot, menyambungnya, menempelkan sulih suara edge-tts,
dan membakar hook di 3 detik pertama. Keluaran: <dir>/episode.mp4 + episode.json.

usage: python episode.py jobs/ep01 --hook "TEXT" [--voice voice.mp3] [--hook-secs 3] [--shot-max 5]

Tanpa --voice, episode keluar tanpa audio. Reels tetap boleh tayang, tapi retensi lebih baik
dengan suara, jadi lengkapi dulu narasinya.
"""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from common import ffprobe, run, tool

W, H, FPS = 1080, 1920, 30
FONTS = ["/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]


def font():
    for f in FONTS:
        if Path(f).exists():
            return f
    return ""


def wrap(s, width=18, max_lines=3):
    """Bagi hook jadi baris pendek, maksimal tiga. Lebih dari itu tidak terbaca di 3 detik."""
    lines, cur = [], ""
    for word in s.split():
        if len(cur) + len(word) + 1 > width and cur:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        sys.exit(f"hook terlalu panjang: {len(lines)} baris, maksimal {max_lines}. Persingkat teksnya.")
    return "\n".join(lines)


def normalise(shot, out, max_secs=0):
    cmd = [tool("ffmpeg"), "-y", "-v", "error", "-i", str(shot),
           "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1",
           "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p"]
    if max_secs:
        cmd += ["-t", str(max_secs)]
    run(cmd + [str(out)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir", help="folder episode, berisi shots/*.mp4")
    ap.add_argument("--hook", default="", help="teks di layar, bahasa Inggris")
    ap.add_argument("--hook-secs", type=float, default=3)
    ap.add_argument("--shot-max", type=float, default=0,
                    help="potong tiap shot jadi N detik (Flow memberi 8 detik, Reels maksimal 60)")
    ap.add_argument("--voice", default="", help="narasi dari edge-tts (mp3/wav)")
    ap.add_argument("--crf", type=int, default=18)
    a = ap.parse_args()

    d = Path(a.dir).resolve()
    shots = sorted(p for p in (d / "shots").glob("*.mp4") if p.stat().st_size)
    if not shots:
        sys.exit(f"tidak ada klip di {d/'shots'}. Unduh shot dari Flow dulu, namai 01.mp4, 02.mp4, dst.")
    if len(shots) < 3:
        sys.exit(f"baru {len(shots)} shot. Episode drama butuh minimal 3, target 11 sampai 12.")

    tmp = d / "work"
    tmp.mkdir(exist_ok=True)
    parts = []
    for i, shot in enumerate(shots, 1):
        out = tmp / f"{i:02d}.mp4"
        normalise(shot, out, a.shot_max)
        parts.append(out)

    (tmp / "list.txt").write_text("".join(f"file '{p}'\n" for p in parts), encoding="utf-8")
    joined = tmp / "joined.mp4"
    run([tool("ffmpeg"), "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", str(tmp / "list.txt"), "-c", "copy", str(joined)])

    out = d / "episode.mp4"
    cmd = [tool("ffmpeg"), "-y", "-v", "error", "-i", str(joined)]
    vf = []
    if a.hook:
        hook_file = tmp / "hook.txt"
        hook_file.write_text(wrap(a.hook), encoding="utf-8")
        vf.append("drawtext=textfile='{}':fontfile='{}':fontsize=54:fontcolor=white:"
                  "box=1:boxcolor=black@0.72:boxborderw=22:line_spacing=10:"
                  "x=(w-text_w)/2:y=h*0.16:enable='lt(t,{})'".format(hook_file, font(), a.hook_secs))
    if a.voice:
        if not Path(a.voice).exists():
            sys.exit(f"berkas suara tidak ada: {a.voice}")
        cmd += ["-i", a.voice]
    if vf:
        cmd += ["-vf", ",".join(vf)]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", str(a.crf), "-pix_fmt", "yuv420p"]
    if a.voice:
        cmd += ["-map", "0:v:0", "-map", "1:a:0", "-c:a", "aac", "-b:a", "192k", "-shortest",
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11"]
    cmd += ["-movflags", "+faststart", str(out)]
    run(cmd)

    info = ffprobe(out)
    streams = {s["codec_type"]: s for s in info["streams"]}
    v = streams.get("video", {})
    assert (v.get("width"), v.get("height")) == (W, H), f"keluaran bukan {W}x{H}"
    dur = float(info["format"]["duration"])
    total = sum(float(ffprobe(p)["format"]["duration"]) for p in parts)
    assert abs(dur - total) < 1.0, f"durasi {dur:.2f}s tidak cocok dengan jumlah shot {total:.2f}s"

    json.dump({"hook": a.hook, "shots": len(shots), "duration": round(dur, 2),
               "voice": bool(a.voice), "size": [W, H], "fps": FPS},
              (d / "episode.json").open("w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{out} jadi: {len(shots)} shot, {dur:.1f} detik, "
          f"{'dengan' if a.voice else 'tanpa'} suara")


if __name__ == "__main__":
    main()
