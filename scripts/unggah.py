"""Post due queue items to a Facebook Page as Reels.

usage: python unggah.py [--sekarang 2026-11-30T19:00] [--kirim] [--berkas jadwal.jsonl]
       python unggah.py --selftest
Without --kirim it only prints what it would send, and changes nothing.
Gates are re-run at upload time: check.py and postcheck.py must still pass.
Token read from ~/.config/hyung-homies/meta.env, never printed.
Reels flow is the three phase Graph API call: start, upload binary, finish published.
"""
import argparse, json, os, sys, urllib.request
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from jadwal import QUEUE, gates, load, parse_time, save  # noqa: E402

ENV = Path.home() / ".config" / "hyung-homies" / "meta.env"
PAUSE = Path.home() / ".config" / "hyung-homies" / "pause"  # kill switch, owner creates this file to stop all uploads
GRAPH = "https://graph.facebook.com/{v}/{page}/video_reels"


def env():
    v = {"version": "v26.0"}
    if not ENV.exists():
        return v
    for line in ENV.read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, _, val = line.partition("=")
            v[k.strip()] = val.strip()
    v["version"] = v.get("GRAPH_VERSION") or v["version"]
    return v


def caption(teks):
    return Path(teks).read_text(encoding="utf-8", errors="replace").strip()


def start_url(e):
    return GRAPH.format(v=e["version"], page=e["META_PAGE_ID"]) + "?upload_phase=start"


def finish_url(e):
    return GRAPH.format(v=e["version"], page=e["META_PAGE_ID"]) + "?upload_phase=finish"


def post(url, data=None, headers=None, binary=None):
    body = binary if binary is not None else (data.encode() if data else None)
    req = urllib.request.Request(url, data=body, headers=headers or {})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read().decode())


def send_reel(e, video: Path, text: str):
    token = e["META_PAGE_TOKEN"]
    r = post(start_url(e), f"access_token={token}&file_size={video.stat().st_size}")
    if "video_id" not in r or "upload_url" not in r:
        raise RuntimeError(f"start failed: {r}")
    post(r["upload_url"], binary=video.read_bytes(),
         headers={"Authorization": f"OAuth {token}", "offset": "0",
                  "file_size": str(video.stat().st_size), "Content-Type": "application/octet-stream"})
    fin = urllib.parse.urlencode({"access_token": token, "video_id": r["video_id"],
                                  "video_state": "PUBLISHED", "description": text})
    out = post(finish_url(e), fin)
    return r["video_id"], out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--berkas", default=str(QUEUE))
    ap.add_argument("--sekarang")
    ap.add_argument("--kirim", action="store_true", help="really publish, default is dry run")
    ap.add_argument("--maks-per-hari", type=int, default=3)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        e = {"version": "v26.0", "META_PAGE_ID": "123", "META_PAGE_TOKEN": "t"}
        assert start_url(e) == "https://graph.facebook.com/v26.0/123/video_reels?upload_phase=start"
        assert finish_url(e).endswith("?upload_phase=finish")
        print("selftest ok")
        return

    now = parse_time(a.sekarang) if a.sekarang else datetime.now()
    if PAUSE.exists():
        print(f"mode berhenti aktif ({PAUSE}), tidak ada yang diunggah")
        return
    rows = load(a.berkas)
    today = now.date().isoformat()
    sent = sum(1 for r in rows if r.get("status") == "terbit" and today in r.get("catatan", ""))
    todo = [r for r in rows if r.get("status") == "antre" and parse_time(r["waktu"]) <= now]
    if not todo:
        print("tidak ada yang jatuh tempo")
        return
    if sent >= a.maks_per_hari:
        print(f"batas {a.maks_per_hari} unggahan per hari sudah tercapai, sisa {len(todo)} menunggu besok")
        return
    e = env()
    for r in todo:
        if sent >= a.maks_per_hari:
            print(f"batas harian tercapai, {len(todo)} item lain dibiarkan di antrean")
            break
        if r["platform"] != "facebook":
            print(f"LEWAT {r['id']} platform {r['platform']} belum didukung otomatis")
            continue
        if not Path(r["klip"]).exists() or not Path(r["teks"]).exists():
            r["status"], r["catatan"] = "gagal", "berkas hilang"
            print(f"GAGAL {r['id']} berkas hilang")
            continue
        fails = gates(Path(r["klip"]), Path(r["teks"]), r.get("campaign"))
        if fails:
            r["status"], r["catatan"] = "gagal", "gerbang gagal saat unggah"
            print(f"GAGAL {r['id']} gerbang gagal:\n" + "\n".join(fails))
            continue
        text = caption(r["teks"])
        if not a.kirim:
            print(f"DRY {r['id']} {r['klip']} {Path(r['klip']).stat().st_size} byte, caption {len(text)} karakter")
            continue
        try:
            vid, out = send_reel(e, Path(r["klip"]), text)
            r["status"], r["catatan"] = "terbit", f"facebook video {vid} {today}"
            sent += 1
            print(f"TERBIT {r['id']} facebook video {vid} {out.get('success', '')}")
        except Exception as ex:
            r["status"], r["catatan"] = "gagal", f"unggah gagal: {str(ex)[:200]}"
            print(f"GAGAL {r['id']} {str(ex)[:200]}")
    save(a.berkas, rows)


if __name__ == "__main__":
    main()
