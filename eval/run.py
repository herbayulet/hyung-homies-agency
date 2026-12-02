"""Jalankan eval/tasks.py, catat token dan hasil.

usage: python3 -I eval/run.py --label baseline [--only 01,02] [--agent software-engineer]

Tiap tugas dijalankan sebagai sesi OpenCode terpisah (opencode run --format json),
jadi angka tokennya tidak tercampur. Hasil di jobs/eval/<label>.json.
"""
import argparse, json, shutil, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tasks import TASKS

AGENT = "software-engineer"


def prepare(task, base):
    """Siapkan berkas kerja. Tugas 'test' memakai salinan berkas yang sudah dirusak."""
    if task["kind"] == "json":
        out = base / "out" / task["file"]
        out.parent.mkdir(parents=True, exist_ok=True)
        return task["prompt"].format(out=out), None

    sb = base / "sandbox" / task["id"]
    sb.mkdir(parents=True, exist_ok=True)
    src = {"app.py": ROOT / "studio" / "app.py", "episode.py": ROOT / "scripts" / "episode.py"}[task["file"]]
    text = src.read_text(encoding="utf-8")
    old, new = task["bug"]
    if old not in text:
        sys.exit(f"{task['id']}: pola bug tidak ditemukan di {src}")
    (sb / task["file"]).write_text(text.replace(old, new, 1), encoding="utf-8")
    (sb / "test.py").write_text(task["test"], encoding="utf-8")
    if task["file"] == "episode.py":
        shutil.copy(ROOT / "scripts" / "common.py", sb / "common.py")
    return task["prompt"].format(sandbox=sb), sb


def run(prompt):
    cmd = ["opencode", "run", "--format", "json", "--archived", "--auto", "--agent", AGENT, prompt]
    t0 = time.time()
    r = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, timeout=600)
    secs = round(time.time() - t0)
    tok = {"input": 0, "output": 0, "reasoning": 0, "cache_read": 0}
    texts, cost = [], 0.0
    for line in (r.stdout or "").splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "text":
            texts.append(ev["part"].get("text", ""))
        elif ev.get("type") == "step_finish":
            cost += ev["part"].get("cost") or 0
            t = ev["part"].get("tokens") or {}
            tok["input"] += t.get("input", 0)
            tok["output"] += t.get("output", 0)
            tok["reasoning"] += t.get("reasoning", 0)
            tok["cache_read"] += (t.get("cache") or {}).get("read", 0)
    return {"text": "\n".join(texts), "tokens": tok, "cost": cost, "seconds": secs,
            "stderr": (r.stderr or "")[-300:], "code": r.returncode}


def check(task, res, base, sb):
    if task["kind"] == "json":
        p = base / "out" / task["file"]
        if not p.exists():
            return False, "jawaban.json tidak ada"
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            return False, f"JSON rusak: {e}"
        for k, v in task.get("expect", {}).items():
            if data.get(k) != v:
                return False, f"{k}={data.get(k)!r}, harusnya {v!r}"
        for k, vals in task.get("expect_contains", {}).items():
            got = data.get(k)
            got = json.dumps(got, ensure_ascii=False).lower() if not isinstance(got, str) else got.lower()
            for v in vals:
                if v.lower() not in got:
                    return False, f"{k} tidak memuat {v!r}"
        return True, "cocok"

    r = subprocess.run([sys.executable, str(sb / "test.py")], cwd=sb, text=True, capture_output=True, timeout=120)
    return r.returncode == 0, (r.stdout or r.stderr).strip()[-160:]


def main():
    global AGENT
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--only", default="")
    ap.add_argument("--agent", default=AGENT)
    a = ap.parse_args()
    AGENT = a.agent

    base = ROOT / "jobs" / "eval" / a.label
    base.mkdir(parents=True, exist_ok=True)
    picked = [t for t in TASKS if not a.only or t["id"][:2] in a.only.split(",")]
    rows = []
    for t in picked:
        prompt, sb = prepare(t, base)
        try:
            res = run(prompt)
        except subprocess.TimeoutExpired:
            rows.append({"id": t["id"], "pass": False, "why": "timeout 600 detik", "tokens": {},
                         "cost": 0, "seconds": 600})
            print(f"{t['id']}: TIMEOUT")
            continue
        ok, why = check(t, res, base, sb)
        row = {"id": t["id"], "pass": ok, "why": why, "tokens": res["tokens"],
               "cost": round(res["cost"], 6), "seconds": res["seconds"],
               "answer": res["text"][-300:]}
        rows.append(row)
        tk = res["tokens"]
        print(f"{t['id']}: {'LULUS' if ok else 'GAGAL'} ({why}) "
              f"in={tk['input']} out={tk['output']} cache={tk['cache_read']} {res['seconds']}s")

    out = ROOT / "jobs" / "eval" / f"{a.label}.json"
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    passed = sum(1 for r in rows if r["pass"])
    tin = sum(r["tokens"].get("input", 0) for r in rows)
    tout = sum(r["tokens"].get("output", 0) for r in rows)
    print(f"\n{a.label}: {passed}/{len(rows)} lulus, input {tin} token, output {tout} token, "
          f"biaya ${round(sum(r['cost'] for r in rows), 6)}")
    print(out)


if __name__ == "__main__":
    main()
