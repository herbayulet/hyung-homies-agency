"""Daily report for the owner, built to be read on a phone.

usage: python harian.py [--berkas jadwal.jsonl] [--kirim] [--sekarang 2026-11-30T21:00]
Without --kirim it prints the report and writes laporan/harian-<tanggal>.md.
With --kirim it also sends it through telegram_bot.py kirim.
Only reads state. Never posts, never changes the queue.
"""
import argparse, json, os, subprocess, sys
from datetime import date, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from jadwal import QUEUE, load, parse_time  # noqa: E402

REPO = HERE.parent
PAUSE = Path.home() / ".config" / "hyung-homies" / "pause"
META = Path.home() / ".config" / "hyung-homies" / "meta.env"
OUT = REPO / "laporan"


def board(path):
    p = Path(path)
    if not p.exists():
        return []
    rows = []
    for line in p.read_text(encoding="utf-8").splitlines()[1:]:
        cols = line.split(",")
        if len(cols) >= 8 and cols[4].isdigit():
            rows.append(cols)
    return rows[-5:]


def build(rows, now):
    hari = now.date().isoformat()
    antre = [r for r in rows if r.get("status") == "antre"]
    terbit = [r for r in rows if r.get("status") == "terbit"]
    gagal = [r for r in rows if r.get("status") == "gagal"]
    due = [r for r in antre if parse_time(r["waktu"]) <= now]
    out = [f"# Laporan {hari}", ""]

    out.append(f"Antrean: {len(antre)} antre, {len(terbit)} terbit, {len(gagal)} gagal.")
    if due:
        out.append(f"Jatuh tempo dan belum jalan: {len(due)}.")
    for r in gagal[-3:]:
        out.append(f"Gagal {r['id']}: {r.get('catatan', '')[:120]}")

    last = board(REPO / "scoreboard.csv")
    if last:
        out += ["", "Posting terakhir:"]
        for c in last:
            out.append(f"- {c[0]} {c[1]} {c[2]} skor {c[3]} views72 {c[4]}")
    else:
        out.append("Scoreboard masih kosong. Belum ada angka untuk dibaca.")

    out += ["", "Bahan:"]
    out.append("token Facebook: " + ("ada" if META.exists() else "BELUM ADA"))
    out.append("mode berhenti: " + ("AKTIF, semua unggah ditahan" if PAUSE.exists() else "normal"))

    perlu = []
    if not META.exists():
        perlu.append("token Facebook belum ada, unggah otomatis mati")
    if PAUSE.exists():
        perlu.append("mode berhenti aktif, hapus berkas pause kalau mau jalan lagi")
    if gagal:
        perlu.append(f"{len(gagal)} item gagal perlu dilihat")
    out += ["", "Perlu kamu:" if perlu else "Perlu kamu: tidak ada."]
    out += [f"- {x}" for x in perlu]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--berkas", default=str(QUEUE))
    ap.add_argument("--sekarang")
    ap.add_argument("--kirim", action="store_true")
    a = ap.parse_args()
    now = parse_time(a.sekarang) if a.sekarang else datetime.now()
    text = build(load(a.berkas), now)
    OUT.mkdir(exist_ok=True)
    path = OUT / f"harian-{now.date().isoformat()}.md"
    path.write_text(text, encoding="utf-8")
    print(text)
    if a.kirim:
        cmd = [sys.executable, "-I", str(HERE / "telegram_bot.py"), "kirim",
               "--jenis", "status", "--judul", f"Laporan {now.date().isoformat()}", "--berkas", str(path)]
        r = subprocess.run(cmd, capture_output=True, text=True)
        print(r.stdout[-500:] or r.stderr[-500:])
        sys.exit(r.returncode)


if __name__ == "__main__":
    main()
