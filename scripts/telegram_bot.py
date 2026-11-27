"""Telegram reporter and approval bot. Standard library only, long polling (no open port).

usage: python telegram_bot.py run
       python telegram_bot.py kirim --jenis rapat|strategi|kode|analisis|biaya|status --judul "..."
                                    [--berkas f.md] [--branch auto/slug]
       python telegram_bot.py --selftest
Config (chmod 600, outside the repo): ~/.config/hyung-homies/telegram.env
  TELEGRAM_BOT_TOKEN=...   TELEGRAM_OWNER_ID=...
Rules: only the owner id can command the bot. An approval button is bound to branch + commit sha;
if the branch moved after the notice, the approval is refused. Merge to main needs its own button.
"""
import argparse, json, os, re, secrets, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from gerbang import scan_text  # noqa: E402

CONF = Path(os.environ.get("HHA_CONFIG", Path.home() / ".config/hyung-homies/telegram.env"))
STATE = Path(os.environ.get("HHA_STATE", Path.home() / ".local/state/hyung-homies"))
REPO = Path(os.environ.get("HHA_REPO", HERE.parent))
DATA = Path(os.environ.get("CLIP_DESK_HOME", REPO))
PEND, OUT = STATE / "pending.json", STATE / "outbox"

BRANCH_RE = re.compile(r"^auto/[a-z0-9][a-z0-9._-]{0,60}$")
CB_RE = re.compile(r"^([atm]):([0-9a-f]{8}):([0-9a-f]{7})$")  # a approve, t tolak, m merge
KINDS = {"rapat", "strategi", "kode", "analisis", "biaya", "status"}
YES, NO = {"oke", "ok", "setuju", "ya", "gas"}, {"tolak", "batal", "tidak"}
MAXLEN = 3500
MENU = [("status", "Status agensi"), ("antrian", "Persetujuan menunggu"), ("rapat", "Notulen rapat terakhir"),
        ("strategi", "Strategi atau riset terbaru"), ("kode", "Usulan kode menunggu"), ("biaya", "Biaya 7 hari"),
        ("kerja", "Suruh agen kerja: /kerja <perintah>"), ("bantuan", "Daftar perintah")]


def load_conf(path=CONF):
    p = Path(path)
    if not p.exists():
        sys.exit(f"config not found: {p}")
    if p.stat().st_mode & 0o077:
        sys.exit(f"{p} must be chmod 600 (the token is inside)")
    conf = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1)
            conf[k.strip()] = v.strip().strip("'\"")
    return conf


def api(token, method, **params):
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/{method}", json.dumps(params).encode(),
                                 {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:  # never include the URL: it holds the token
        raise RuntimeError(f"telegram {method} http {e.code}") from None
    except Exception as e:
        raise RuntimeError(f"telegram {method} failed: {type(e).__name__}") from None
    if not data.get("ok"):
        raise RuntimeError(f"telegram {method}: {data.get('description')}")
    return data["result"]


def jload(p, default):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def jsave(p, obj):
    p = Path(p); p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    os.chmod(tmp, 0o600); tmp.replace(p)


def git(*a):
    return subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True)


def sha_of(branch):
    if not BRANCH_RE.match(branch or ""):
        return None
    r = git("rev-parse", "--verify", "--quiet", f"refs/heads/{branch}")
    return r.stdout.strip() or None


def safe(text):
    """Never send text that looks like it holds a secret."""
    return "[disembunyikan: teks mengandung pola rahasia]" if scan_text(text) else text


def new_item(kind, title, text, branch=None):
    if kind not in KINDS:
        raise ValueError(f"jenis harus salah satu dari {sorted(KINDS)}")
    if scan_text(title + "\n" + text):
        raise ValueError("teks mengandung pola rahasia, tidak dikirim")
    sha = None
    if branch:
        sha = sha_of(branch)
        if not sha:
            raise ValueError("cabang tidak valid atau tidak ditemukan")
    return {"id": secrets.token_hex(4), "kind": kind, "title": title[:120], "text": text[:MAXLEN],
            "branch": branch, "sha": sha, "status": "pending" if branch else "info"}


def is_owner(update, owner):
    src = (update.get("callback_query") or update.get("message") or {}).get("from") or {}
    return str(src.get("id")) == str(owner)


def pending_ids(pend):
    return [i for i, x in pend.items() if x.get("branch") and x["status"] == "pending"]


def target_for_text(pend, reply_to):
    if reply_to:
        for i, x in pend.items():
            if x.get("msg_id") == reply_to and x["status"] == "pending" and x.get("branch"):
                return i
    ids = pending_ids(pend)
    return ids[0] if len(ids) == 1 else None


def do_approve(item):
    b = item["branch"]
    if sha_of(b) != item["sha"]:
        return False, "Cabang berubah sejak laporan. Minta laporan baru."
    head = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if head != b:
        return False, f"Checkout cabang {b} dulu (sekarang {head})."
    if git("status", "--porcelain").stdout.strip():
        return False, "Ada perubahan yang belum di-commit."
    g = subprocess.run([sys.executable, "-I", str(HERE / "gerbang.py"), "--repo", str(REPO)], capture_output=True, text=True)
    if g.returncode:
        return False, "Gerbang gagal:\n" + "\n".join(g.stdout.strip().splitlines()[-5:])
    p = git("push", "origin", b)
    if p.returncode:
        return False, "Push gagal: " + (p.stderr.strip().splitlines() or ["?"])[-1]
    msg = f"Di-push: {b}"
    if shutil.which("gh"):
        r = subprocess.run(["gh", "pr", "create", "--base", "main", "--head", b, "--title", item["title"],
                            "--body", f"Disetujui pemilik lewat Telegram (item {item['id']})."],
                           capture_output=True, text=True, cwd=REPO)
        msg += f"\nPR: {r.stdout.strip()}" if r.returncode == 0 else "\nPR gagal dibuat, buka manual."
    else:
        msg += "\n(gh belum terpasang, buka PR manual)"
    return True, msg


def do_merge(item):
    if not shutil.which("gh"):
        return False, "gh belum terpasang."
    b = item["branch"]
    remote = git("ls-remote", "origin", f"refs/heads/{b}").stdout.split()[:1]
    if remote != [item["sha"]]:
        return False, "Cabang di GitHub berbeda dari yang disetujui. Merge dibatalkan."
    r = subprocess.run(["gh", "pr", "merge", b, "--squash"], capture_output=True, text=True, cwd=REPO)
    return r.returncode == 0, ("Digabung ke main." if r.returncode == 0 else "Merge gagal: " + (r.stderr.strip().splitlines() or ["?"])[-1])


def newest(*patterns, limit=MAXLEN):
    files = [f for pat in patterns for f in DATA.glob(pat)]
    if not files:
        return "[BELUM ADA DATA]"
    f = max(files, key=lambda x: x.stat().st_mtime)
    return safe(f"{f.relative_to(DATA)}\n\n{f.read_text(encoding='utf-8', errors='replace')}")[:limit]


def listing(pend, only=None):
    rows = [f"{i} [{x['kind']}] {x['title']} ({x['status']})" for i, x in pend.items()
            if x["status"] in ("pending", "pushed") and (only is None or x["kind"] == only)]
    return "\n".join(rows) or "Tidak ada."


def command(cmd, pend):
    if cmd in ("/start", "/bantuan"):
        return "Perintah:\n" + "\n".join(f"/{c} : {d}" for c, d in MENU) + "\n\nBalas 'oke' pada laporan untuk menyetujui push, atau pakai tombol."
    if cmd == "/status":
        return newest("jobs/*/agency/status.md") + f"\n\nMenunggu persetujuan: {len(pending_ids(pend))}"
    if cmd == "/rapat":
        return newest("jobs/*/agency/rapat/*/notulen.md")
    if cmd == "/strategi":
        return newest("jobs/*/agency/strategi.md", "riset-30-hari.md")
    if cmd == "/kode":
        return listing(pend, "kode")
    if cmd == "/antrian":
        return listing(pend)
    if cmd == "/biaya":
        r = subprocess.run([sys.executable, "-I", str(HERE / "biaya.py"), "week", "--file", str(DATA / "biaya.csv")],
                           capture_output=True, text=True)
        return (r.stdout or r.stderr).strip()[:500] or "[BELUM ADA DATA]"
    if cmd == "/kerja":
        return "Tulis /kerja lalu perintahnya, contoh: /kerja lanjut klip dari kampanye tadi. Butuh telegram_bridge.py aktif."
    return "Perintah tidak dikenal. Ketik /bantuan."


def send(token, chat, text, buttons=None, **kw):
    params = {"chat_id": chat, "text": safe(text)[:4000], **kw}
    if buttons:
        params["reply_markup"] = {"inline_keyboard": [buttons]}
    return api(token, "sendMessage", **params)


def flush_outbox(token, owner):
    for f in sorted(OUT.glob("*.json")) if OUT.exists() else []:
        item = jload(f, None)
        if not item or "id" not in item:
            f.unlink(missing_ok=True); continue
        text = f"[{item['kind']}] {item['title']}\n\n{item['text']}"
        buttons = None
        if item.get("branch"):
            s7 = item["sha"][:7]
            text += f"\n\nCabang: {item['branch']} ({s7})\nBalas 'oke' atau tekan tombol."
            buttons = [{"text": "Setuju: push + PR", "callback_data": f"a:{item['id']}:{s7}"},
                       {"text": "Tolak", "callback_data": f"t:{item['id']}:{s7}"}]
        m = send(token, owner, text, buttons)
        item["msg_id"] = m["message_id"]
        pend = jload(PEND, {}); pend[item["id"]] = item; jsave(PEND, pend)
        f.unlink(missing_ok=True)


def act(token, owner, action, iid, pend, say):
    item = pend[iid]
    if action == "t":
        item["status"] = "rejected"; jsave(PEND, pend); return say("Ditolak. Tidak ada yang di-push.")
    if action == "a":
        ok, msg = do_approve(item)
        if ok:
            item["status"] = "pushed"; jsave(PEND, pend)
            s7 = item["sha"][:7]
            return send(token, owner, msg, [{"text": "Gabung ke main", "callback_data": f"m:{iid}:{s7}"}])
        return say(msg)
    ok, msg = do_merge(item)
    if ok:
        item["status"] = "merged"; jsave(PEND, pend)
    return say(msg)


def handle(token, owner, u):
    if not is_owner(u, owner):
        return
    pend = jload(PEND, {})
    cb = u.get("callback_query")
    if cb:
        say = lambda t: send(token, owner, t)  # noqa: E731
        m = CB_RE.match(cb.get("data", ""))
        item = pend.get(m.group(2)) if m else None
        need = {"a": "pending", "t": "pending", "m": "pushed"}.get(m.group(1)) if m else None
        if not m or not item or not item.get("sha", "").startswith(m.group(3)) or item["status"] != need:
            api(token, "answerCallbackQuery", callback_query_id=cb["id"], text="Kedaluwarsa atau sudah diproses")
            return
        api(token, "answerCallbackQuery", callback_query_id=cb["id"], text="Diproses")
        return act(token, owner, m.group(1), m.group(2), pend, say)
    msg = u.get("message") or {}
    text = (msg.get("text") or "").strip()
    if text.startswith("/"):
        kb = {"keyboard": [[{"text": "/status"}, {"text": "/antrian"}, {"text": "/rapat"}],
                           [{"text": "/strategi"}, {"text": "/kode"}, {"text": "/biaya"}]], "resize_keyboard": True}
        extra = {"reply_markup": kb} if text.split()[0].split("@")[0].lower() == "/start" else {}
        return send(token, owner, command(text.split()[0].split("@")[0].lower(), pend), **extra)
    word = text.lower().strip(" .!")
    if word in YES | NO:
        iid = target_for_text(pend, (msg.get("reply_to_message") or {}).get("message_id"))
        if not iid:
            return send(token, owner, f"Ada {len(pending_ids(pend))} antrian. Balas pesan laporannya atau pakai tombol.")
        return act(token, owner, "a" if word in YES else "t", iid, pend, lambda t: send(token, owner, t))


def run():
    conf = load_conf()
    token, owner = conf.get("TELEGRAM_BOT_TOKEN"), conf.get("TELEGRAM_OWNER_ID")
    if not token:
        sys.exit("TELEGRAM_BOT_TOKEN missing")
    api(token, "setMyCommands", commands=[{"command": c, "description": d} for c, d in MENU])
    print("bot running" + ("" if owner else " in setup mode (no owner id yet)"))
    offset = 0
    while True:
        try:
            if owner:
                flush_outbox(token, owner)
            for u in api(token, "getUpdates", offset=offset, timeout=10, allowed_updates=["message", "callback_query"]):
                offset = u["update_id"] + 1
                if not owner:  # setup mode: tell the sender their id, do nothing else
                    chat = (u.get("message") or {}).get("chat", {}).get("id")
                    if chat:
                        api(token, "sendMessage", chat_id=chat, text=f"ID Telegram Anda: {chat}\nTaruh di TELEGRAM_OWNER_ID lalu jalankan ulang bot.")
                    continue
                handle(token, owner, u)
        except Exception as e:
            print("error:", e)
            time.sleep(5)


def kirim(a):
    text = Path(a.berkas).read_text(encoding="utf-8") if a.berkas else ""
    item = new_item(a.jenis, a.judul, text, a.branch)
    jsave(OUT / f"{item['id']}.json", item)
    print(item["id"])


def selftest():
    ok = ["auto/2026-11-20-bobot", "auto/a", "auto/x.y_z-1"]
    bad = ["main", "auto/-x", "auto/../x", "auto/a b", "--upload-pack=x", "auto/", "auto/A", "x/auto/y"]
    assert all(BRANCH_RE.match(b) for b in ok) and not any(BRANCH_RE.match(b) for b in bad)
    assert CB_RE.match("a:1a2b3c4d:abc1234") and not CB_RE.match("a:xyz:abc1234") and not CB_RE.match("x:1a2b3c4d:abc1234")
    assert is_owner({"message": {"from": {"id": 7}}}, "7") and not is_owner({"message": {"from": {"id": 8}}}, "7")
    assert is_owner({"callback_query": {"from": {"id": 7}}}, 7) and not is_owner({}, "7")
    p = {"a": {"branch": "auto/x", "status": "pending", "msg_id": 5}, "b": {"branch": "auto/y", "status": "pending", "msg_id": 6}}
    assert target_for_text(p, 6) == "b" and target_for_text(p, None) is None
    assert target_for_text({"a": p["a"]}, None) == "a"
    assert target_for_text({"a": {**p["a"], "status": "pushed"}}, 5) is None
    try:
        new_item("rapat", "t", "x " + "ghp_" + "a" * 30); assert False
    except ValueError:
        pass
    try:
        new_item("hack", "t", "x"); assert False
    except ValueError:
        pass
    assert new_item("rapat", "t", "isi aman")["status"] == "info"
    assert safe("kunci " + "ghp_" + "a" * 30).startswith("[disembunyikan")
    d = tempfile.mkdtemp(); f = Path(d, "c.env"); f.write_text("TELEGRAM_BOT_TOKEN='abc'\nTELEGRAM_OWNER_ID=1\n")
    os.chmod(f, 0o644)
    try:
        load_conf(f); assert False
    except SystemExit:
        pass
    os.chmod(f, 0o600)
    assert load_conf(f) == {"TELEGRAM_BOT_TOKEN": "abc", "TELEGRAM_OWNER_ID": "1"}
    print("telegram_bot selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", choices=["run", "kirim"]); ap.add_argument("--jenis"); ap.add_argument("--judul")
    ap.add_argument("--berkas"); ap.add_argument("--branch"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.cmd == "run":
        return run()
    if a.cmd == "kirim":
        if not (a.jenis and a.judul):
            ap.error("kirim needs --jenis and --judul")
        return kirim(a)
    ap.error("command required")


if __name__ == "__main__":
    main()
