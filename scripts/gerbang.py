"""Gate every change must pass before it leaves this machine.

usage: python gerbang.py [--repo DIR]
       python gerbang.py --selftest
Checks (exit 1 on any failure):
  1. every scripts/*.py that has --selftest still passes it
  2. no secrets in tracked files (set GERBANG_BLOCK="word1,word2" to also block personal terms)
  3. no files that must stay local (.env, ledgers, video, jobs/, node_modules/)
"""
import argparse, os, re, subprocess, sys
from pathlib import Path

SECRET = [
    (r"ghp_[A-Za-z0-9]{20,}", "GitHub token"),
    (r"github_pat_[A-Za-z0-9_]{20,}", "GitHub token"),
    (r"\bsk-[A-Za-z0-9]{20,}", "API key"),
    (r"AKIA[0-9A-Z]{16}", "AWS key"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"(?i)\b(password|passwd|secret|api[_-]?key|token)\b\s*[:=]\s*['\"][^'\"\s]{8,}['\"]", "hardcoded credential"),
]
LOCAL_ONLY = re.compile(r"(^|/)(\.env[^/]*|biaya\.csv|scoreboard\.csv|payouts\.csv|jobs/.*|node_modules/.*)$|\.(mp4|wav)$")
SKIP_DIRS = {".git", ".venv", "node_modules", "__pycache__"}
SKIP_SUFFIX = {".png", ".jpg", ".gif", ".ttf", ".otf", ".ico", ".zip", ".onnx"}


def files(root):
    r = subprocess.run(["git", "-C", str(root), "ls-files"], capture_output=True, text=True)
    if r.returncode == 0 and r.stdout.strip():
        return [Path(p) for p in r.stdout.splitlines()]
    out = []
    for d, ds, fs in os.walk(root):
        ds[:] = [x for x in ds if x not in SKIP_DIRS]
        out += [(Path(d) / f).relative_to(root) for f in fs]
    return out


def scan_text(text, blocked=()):
    hits = [name for pat, name in SECRET if re.search(pat, text)]
    hits += [f"blocked term '{w}'" for w in blocked if w and w.lower() in text.lower()]
    return hits


def check(root, blocked=()):
    fails = []
    for rel in files(root):
        s = str(rel)
        if LOCAL_ONLY.search(s):
            fails.append(f"{s}: must stay local")
            continue
        p = Path(root) / rel
        if p.suffix.lower() in SKIP_SUFFIX or not p.is_file() or p.stat().st_size > 1_000_000 or p.name == "gerbang.py":
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        fails += [f"{s}: {h}" for h in scan_text(text, blocked)]
    for sc in sorted(Path(root, "scripts").glob("*.py")):
        if sc.name == "gerbang.py" or "--selftest" not in sc.read_text(encoding="utf-8", errors="ignore"):
            continue
        r = subprocess.run([sys.executable, "-I", str(sc), "--selftest"], capture_output=True, text=True, cwd=root)
        if r.returncode != 0:
            fails.append(f"scripts/{sc.name}: selftest failed: {(r.stderr or r.stdout).strip().splitlines()[-1:]}")
    return fails


def selftest():
    assert scan_text("x = " + "ghp_" + "a" * 30) == ["GitHub token"]
    assert scan_text("api_key = '" + "x" * 12 + "'") == ["hardcoded credential"]
    assert scan_text("TOKEN = os.environ.get('TWITCH_TOKEN')") == []
    assert scan_text("hello Budi", ["budi"]) == ["blocked term 'budi'"]
    assert LOCAL_ONLY.search("jobs/a/clip.mp4") and LOCAL_ONLY.search("x/.env.local") and LOCAL_ONLY.search("biaya.csv")
    assert not LOCAL_ONLY.search("scripts/biaya.py")
    print("gerbang selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="."); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    fails = check(Path(a.repo), os.environ.get("GERBANG_BLOCK", "").split(","))
    for f in fails:
        print("FAIL", f)
    print(f"{len(fails)} fail")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
