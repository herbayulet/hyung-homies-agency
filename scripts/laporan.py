"""Daily report to the owner: one before work, one after. Sent through the Telegram outbox.

usage: python laporan.py mulai   --rencana "a; b; c"
       python laporan.py selesai --hasil "a; b" [--belum "c"]
       python laporan.py --selftest
Budget numbers come from biaya.csv (cost ledger). `mulai` exits 1 when a limit is hit: the agency sleeps today.
Defaults fit the OpenCode Go plan ($100/month): $3/day, $45/week, $100/month. Override with flags.
"""
import argparse, sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import biaya  # noqa: E402


def bullets(text):
    return "\n".join(f"- {x.strip()}" for x in (text or "").split(";") if x.strip()) or "- (kosong)"


def budget_lines(rows, cur, lim):
    names = ("Hari ini", "7 hari", "30 hari")
    spent = biaya.windows(rows, cur)
    lines, over = [], False
    for n, v, l in zip(names, spent, lim):
        over |= v >= l
        lines.append(f"{n}: {v:g} dari {l:g} {cur}" + (" (HABIS)" if v >= l else ""))
    return "\n".join(lines), over


def build(kind, rows, a):
    budget, over = budget_lines(rows, a.mata_uang, (a.harian, a.mingguan, a.bulanan))
    head = f"{date.today().isoformat()}"
    if kind == "mulai":
        status = "TIDUR: batas biaya tercapai, tidak ada pekerjaan hari ini." if over else "Jalan."
        body = f"Rencana hari ini:\n{bullets(a.rencana)}\n\nBiaya:\n{budget}\n\nStatus: {status}"
        return f"Mulai kerja {head}", body, over
    body = f"Selesai:\n{bullets(a.hasil)}\n\nBelum selesai:\n{bullets(a.belum)}\n\nBiaya:\n{budget}"
    return f"Selesai kerja {head}", body, over


def selftest():
    class A: mata_uang, harian, mingguan, bulanan, rencana, hasil, belum = "USD", 3, 45, 100, "a; b", "x", ""
    rows = [{"date": date.today().isoformat(), "item": "t", "amount": "1.5", "currency": "USD", "note": ""}]
    t, b, over = build("mulai", rows, A)
    assert not over and "- a\n- b" in b and "Hari ini: 1.5 dari 3 USD" in b
    rows[0]["amount"] = "3"
    assert build("mulai", rows, A)[2] and "(HABIS)" in build("selesai", rows, A)[1]
    assert bullets("") == "- (kosong)"
    print("laporan selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", choices=["mulai", "selesai"])
    ap.add_argument("--rencana"); ap.add_argument("--hasil"); ap.add_argument("--belum")
    ap.add_argument("--file", default="biaya.csv"); ap.add_argument("--mata-uang", default="USD")
    ap.add_argument("--harian", type=float, default=3); ap.add_argument("--mingguan", type=float, default=45)
    ap.add_argument("--bulanan", type=float, default=100); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.cmd:
        ap.error("command required")
    if a.cmd == "mulai" and not a.rencana or a.cmd == "selesai" and not a.hasil:
        ap.error("mulai needs --rencana, selesai needs --hasil")
    title, body, over = build(a.cmd, biaya.read(a.file), a)
    from telegram_bot import new_item, jsave, OUT
    item = new_item("status", title, body)
    jsave(OUT / f"{item['id']}.json", item)
    print(f"{title}: antre di outbox ({item['id']}); bot `run` yang mengirim")
    sys.exit(1 if a.cmd == "mulai" and over else 0)


if __name__ == "__main__":
    main()
