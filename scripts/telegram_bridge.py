"""Jembatan Telegram ke OpenCode. Pesan owner jadi prompt sesi, balasan dikirim balik.

usage: python3 scripts/telegram_bridge.py run [--session ses_...]
       python3 scripts/telegram_bridge.py check     # buktikan token dan owner id terbaca
       python3 scripts/telegram_bridge.py selftest  # tanpa jaringan

Satu perintah satu turn model. Owner saja. Token dibaca dari
~/.config/hyung-homies/telegram.env, tidak pernah ditulis ke log atau repo.
"""
import argparse, json, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from telegram_bot import (  # noqa: E402
    NO, PEND, YES, api, command, flush_outbox, handle, is_owner, jload, load_conf, safe, send,
)

ROOT = Path(__file__).resolve().parent.parent
MAXLEN = 4000
# Sesi khusus Telegram (dibuat 27 Nov 2026). Sesi obrolan TUI lama terlalu besar:
# satu turn bisa lewat 5 menit. Sesi baru: sekitar 2 detik per turn.
DEFAULT_SESSION = "ses_de2369ef1ffe1cYmV5iWeuzHKn"
# Perintah yang dijawab skrip tanpa model (gratis). Sisanya jadi prompt agen.
INSTANT = {"/start", "/bantuan", "/status", "/antrian", "/rapat", "/strategi", "/kode", "/biaya"}


def parse(stdout):
    """Ambil teks asisten dari keluaran `opencode run --format json` (satu JSON per baris)."""
    out = []
    for line in stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "text":
            out.append(ev.get("part", {}).get("text", ""))
    return "".join(out).strip()


def ask(text, session, timeout=900):
    """Kirim satu pesan ke sesi OpenCode dan kembalikan teks balasannya."""
    cmd = ["opencode", "run", "--format", "json", "--auto", "--session", session, text]
    try:
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return f"Timeout {timeout} detik. Pekerjaan mungkin masih jalan; cek sesi {session}."
    reply = parse(p.stdout)
    if reply:
        return reply
    err = (p.stderr or "").strip().splitlines()
    return "Gagal tanpa balasan. " + (err[-1] if err else f"exit {p.returncode}")


def chunks(text):
    return [text[i:i + MAXLEN] for i in range(0, len(text), MAXLEN)]


def kirim_panjang(token, chat, text):
    for part in chunks(text):
        send(token, chat, part)


def run(session):
    conf = load_conf()
    token, owner = conf.get("TELEGRAM_BOT_TOKEN"), conf.get("TELEGRAM_OWNER_ID")
    if not token:
        sys.exit("TELEGRAM_BOT_TOKEN missing")
    if not owner:
        sys.exit("TELEGRAM_OWNER_ID missing; jalankan `telegram_bot.py run` sekali untuk mendapat id")
    me = api(token, "getMe") or {}
    send(token, owner, f"Jembatan aktif sebagai @{me.get('username', '?')}.\nSesi: {session}\nKetik apa saja untuk mulai.")
    # Buang antrean lama supaya pesan sebelum bot hidup tidak dijalankan ulang.
    offset = 0
    for u in api(token, "getUpdates", offset=0, timeout=0) or []:
        offset = u["update_id"] + 1
    print("bridge running", session)
    while True:
        try:
            flush_outbox(token, owner)  # laporan dari `telegram_bot.py kirim` ikut terkirim
            for u in api(token, "getUpdates", offset=offset, timeout=30) or []:
                offset = u["update_id"] + 1
                if not is_owner(u, owner):
                    continue
                # Tombol setuju/tolak/merge dan balasan ya/tidak ditangani bot (bisa push).
                if u.get("callback_query"):
                    handle(token, owner, u)
                    continue
                msg = u.get("message") or {}
                text = (msg.get("text") or "").strip()
                if not text:
                    continue
                chat = msg["chat"]["id"]
                if text.lower().strip(" .!") in YES | NO:
                    handle(token, owner, u)
                    continue
                head = text.split()[0].split("@")[0].lower()
                if head in INSTANT:
                    send(token, chat, command(head, jload(PEND, {})))
                    continue
                if head == "/kerja":
                    text = text[len("/kerja"):].strip()
                    if not text:
                        send(token, chat, "Tulis perintahnya setelah /kerja. Contoh: /kerja lanjut klip kampanye tadi.")
                        continue
                api(token, "sendChatAction", chat_id=chat, action="typing")
                ack = send(token, chat, "_diterima, dikerjakan_")
                reply = ask(text[:MAXLEN], session)
                # Sunting pesan ack dengan hasil bila muat; kalau tidak, kirim pesan baru.
                mid = (ack or {}).get("message_id")
                if mid and len(reply) <= MAXLEN:
                    api(token, "editMessageText", chat_id=chat, message_id=mid, text=safe(reply)[:MAXLEN])
                else:
                    kirim_panjang(token, chat, reply)
        except Exception as e:  # jaringan putus: tunggu sebentar, jangan mati
            print("error:", e)
            time.sleep(5)


def check():
    conf = load_conf()
    token, owner = conf.get("TELEGRAM_BOT_TOKEN"), conf.get("TELEGRAM_OWNER_ID")
    if not token:
        return "TELEGRAM_BOT_TOKEN missing"
    me = api(token, "getMe") or {}
    ok = api(token, "sendMessage", chat_id=owner, text="Cek jembatan: token dan owner id terbaca.") if owner else None
    return f"bot @{me.get('username', '?')} ok, owner {'terkirim' if ok else 'kosong'}"


def selftest():
    sample = '\n'.join([
        json.dumps({"type": "step_start", "sessionID": "ses_x"}),
        json.dumps({"type": "text", "part": {"text": "halo "}}),
        json.dumps({"type": "text", "part": {"text": "dunia"}}),
        json.dumps({"type": "step_finish"}),
    ])
    assert parse(sample) == "halo dunia", parse(sample)
    assert parse("bukan json") == ""
    assert len(DEFAULT_SESSION) > 10
    assert [len(x) for x in chunks("a" * (MAXLEN * 2 + 1))] == [MAXLEN, MAXLEN, 1]
    print("selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["run", "check", "selftest"])
    ap.add_argument("--session", default=DEFAULT_SESSION)
    a = ap.parse_args()
    if a.mode == "selftest":
        return selftest()
    if a.mode == "check":
        return print(check())
    run(a.session)


if __name__ == "__main__":
    main()
