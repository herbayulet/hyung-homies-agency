"""Posting queue that refuses a clip until the mandatory gates pass.

usage: python jadwal.py tambah --klip f.mp4 --teks copy.md --platform tiktok --waktu 2026-11-28T19:00
                              [--campaign campaigns.md] [--hak "kampanye: Whop GTA6"]
       python jadwal.py siap [--sekarang 2026-11-28T19:05]
       python jadwal.py daftar
       python jadwal.py tandai --id abcd1234 --status terbit|gagal [--catatan "..."]
       python jadwal.py --selftest
The queue stores paths and metadata only. It does not upload; platform login and tokens stay with the owner.
Gates on tambah: clean rights, check.py PASS, postcheck.py PASS. Queue file: $CLIP_DESK_HOME/jadwal.jsonl
"""
import argparse, hashlib, json, os, subprocess, sys, tempfile
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUEUE = Path(os.environ.get("CLIP_DESK_HOME", Path.cwd())) / "jadwal.jsonl"


def parse_time(s):
    for f in ("%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M"):
        try:
            return datetime.strptime(s, f)
        except ValueError:
            pass
    sys.exit(f"unreadable time: {s} (use 2026-11-28T19:00)")


def load(path):
    p = Path(path)
    if not p.exists():
        return []
    try:
        return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
    except json.JSONDecodeError as e:
        sys.exit(f"broken queue {p}: {e}")


def save(path, rows):
    Path(path).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


def entry(clip, teks, platform, waktu, hak, campaign=None):
    if not hak.strip():
        sys.exit("hak wajib: isi kampanye resmi atau izin tertulis")
    if "tahan" in hak.lower():
        sys.exit("hak TAHAN: klip tidak boleh masuk antrean")
    now = datetime.now()
    return {"id": hashlib.sha1(f"{clip}|{platform}|{waktu}".encode()).hexdigest()[:8],
            "klip": str(clip), "teks": str(teks), "platform": platform.lower(),
            "waktu": parse_time(waktu).isoformat(timespec="minutes"), "hak": hak.strip(),
            "campaign": str(campaign) if campaign else None, "status": "antre",
            "dibuat": now.isoformat(timespec="minutes"), "catatan": ""}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode == 0, (r.stdout + r.stderr).strip()


def gates(clip, teks, campaign):
    check = [sys.executable, "-I", str(HERE / "check.py"), str(clip)]
    if campaign:
        check += ["--campaign", str(campaign)]
    fails = []
    for name, cmd in (("check.py", check), ("postcheck.py", [sys.executable, "-I", str(HERE / "postcheck.py"), str(teks)])):
        ok, out = run(cmd)
        if not ok:
            fails.append(f"{name}:\n{out}")
    return fails


def due(rows, now):
    return [r for r in rows if r.get("status") == "antre" and parse_time(r["waktu"]) <= now]


def cmd_tambah(a):
    clip, teks = Path(a.klip), Path(a.teks)
    for p in (clip, teks):
        if not p.exists():
            sys.exit(f"not found: {p}")
    row = entry(clip, teks, a.platform, a.waktu, a.hak, a.campaign)
    rows = load(a.berkas)
    if any(r["id"] == row["id"] for r in rows):
        sys.exit(f"already queued: {row['id']}")
    fails = gates(clip, teks, a.campaign)
    if fails:
        print("GAGAL GERBANG, tidak masuk antrean")
        for f in fails:
            print(f)
        sys.exit(1)
    save(a.berkas, rows + [row])
    print(f"{row['id']} {row['waktu']} {row['platform']} antre")


def cmd_siap(a):
    now = parse_time(a.sekarang) if a.sekarang else datetime.now()
    rows = due(load(a.berkas), now)
    for r in rows:
        miss = [p for p in (r["klip"], r["teks"]) if not Path(p).exists()]
        print(("RUSAK" if miss else "SIAP"), r["id"], r["waktu"], r["platform"], r["klip"],
              "hilang: " + ", ".join(miss) if miss else "")
    print(f"{len(rows)} siap")


def cmd_daftar(a):
    rows = load(a.berkas)
    for r in rows:
        print(r["id"], r["waktu"], r["platform"], r["status"], r["klip"])
    print(f"{len(rows)} antrean")


def cmd_tandai(a):
    rows = load(a.berkas)
    row = next((r for r in rows if r["id"] == a.id), None)
    if not row:
        sys.exit(f"no queue item: {a.id}")
    row["status"] = a.status
    row["catatan"] = a.catatan or ""
    row["ditandai"] = datetime.now().isoformat(timespec="minutes")
    save(a.berkas, rows)
    print(f"{row['id']} {row['status']}")


def selftest():
    d = Path(tempfile.mkdtemp())
    q = d / "jadwal.jsonl"
    row = entry("a.mp4", "a.md", "TikTok", "2026-11-28T19:00", "kampanye: Whop GTA6")
    assert row["platform"] == "tiktok" and row["status"] == "antre" and len(row["id"]) == 8
    assert parse_time("2026-11-28 19:00") == parse_time("2026-11-28T19:00")
    save(q, [row])
    assert due(load(q), parse_time("2026-11-28T18:59")) == []
    assert [r["id"] for r in due(load(q), parse_time("2026-11-28T19:00"))] == [row["id"]]
    for bad in ("", "TAHAN"):
        try:
            entry("a.mp4", "a.md", "tiktok", "2026-11-28T19:00", bad)
            assert False
        except SystemExit:
            pass
    try:
        parse_time("28-11-2026")
        assert False
    except SystemExit:
        pass
    print("jadwal selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", choices=["tambah", "siap", "daftar", "tandai"])
    ap.add_argument("--klip"); ap.add_argument("--teks"); ap.add_argument("--platform")
    ap.add_argument("--waktu"); ap.add_argument("--hak"); ap.add_argument("--campaign")
    ap.add_argument("--sekarang"); ap.add_argument("--id")
    ap.add_argument("--status", choices=["terbit", "gagal"]); ap.add_argument("--catatan")
    ap.add_argument("--berkas", default=str(QUEUE)); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.cmd == "tambah":
        need = {"klip": a.klip, "teks": a.teks, "platform": a.platform, "waktu": a.waktu, "hak": a.hak}
        missing = [k for k, v in need.items() if not v]
        if missing:
            sys.exit("missing: " + ", ".join(missing))
        return cmd_tambah(a)
    if a.cmd == "siap":
        return cmd_siap(a)
    if a.cmd == "daftar":
        return cmd_daftar(a)
    if a.cmd == "tandai":
        if not (a.id and a.status):
            sys.exit("tandai needs --id and --status")
        return cmd_tandai(a)
    ap.error("pick a command: tambah, siap, daftar, tandai")


if __name__ == "__main__":
    main()
