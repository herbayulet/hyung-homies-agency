"""Susun folder siap publik dari harness/, lalu periksa kebocoran.

usage: python3 -I scripts/publik.py [--out ~/lontar-publish]

Yang dilakukan:
1. Menyalin berkas publik ke folder tujuan dengan susunan datar (memory.py di akar).
2. Menulis ulang path di README dari harness/memory.py menjadi memory.py.
3. Memeriksa pola berbahaya: path rumah pengguna, token, basis data pribadi.
4. Menjalankan tes di folder hasil.

Tidak melakukan commit atau push. Itu tetap milik pemilik.
"""
import argparse, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "harness"
FILES = ["memory.py", "tasks.py", "project.py", "dashboard.py", "local.py", "coach.py", "arena.py", "blueprint.py", "news.py", "demo.py", "lontar.py", "install.py", "setup.py", "test_memory.py", "test_tasks.py", "test_project.py", "test_dashboard.py", "test_local.py", "test_coach.py", "test_arena.py", "test_blueprint.py", "test_news.py", "test_install.py", "test_cli.py", "test_setup.py", "LICENSE", "README.md", "README.id.md", ".gitignore"]
DIRS = [".github", "examples", "assets"]
BAD = [
    (re.compile(r"/home/[a-z][\w.-]*/"), "path rumah Linux"),
    (re.compile(r"[A-Z]:\\\\Users\\\\", re.I), "path rumah Windows"),
    (re.compile(r"(ghp_|github_pat_|sk-[A-Za-z0-9]{20,}|xoxb-)"), "token"),
    (re.compile(r"BEGIN (RSA|OPENSSH) PRIVATE KEY"), "kunci privat"),
]
TEXT_EXT = {".py", ".md", ".jsonl", ".yml", ".yaml", ".txt", ".json"}


def build(out):
    if (out / ".git").exists():
        sys.exit(f"{out} adalah repo git. Pakai --out lain, atau hapus sendiri kalau memang mau dibuat ulang.")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for f in FILES:
        shutil.copy(SRC / f, out / f)
    for d in DIRS:
        shutil.copytree(SRC / d, out / d)
    for name in ("README.md", "README.id.md"):
        p = out / name
        t = p.read_text(encoding="utf-8")
        t = t.replace("harness/memory.py", "memory.py").replace("harness/test_memory.py", "test_memory.py")
        p.write_text(t, encoding="utf-8")


def scan(out):
    bad = []
    for p in out.rglob("*"):
        if not p.is_file() or p.suffix not in TEXT_EXT:
            continue
        t = p.read_text(encoding="utf-8", errors="replace")
        for rx, why in BAD:
            if rx.search(t):
                bad.append(f"{p.relative_to(out)}: {why}")
    for name in ("memory.db", "catatan.jsonl", "catatan.md"):
        if (out / name).exists():
            bad.append(f"{name}: data pribadi tidak boleh ikut")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(Path.home() / "lontar-publish"))
    a = ap.parse_args()
    out = Path(a.out)
    build(out)
    bad = scan(out)
    if bad:
        print("GAGAL, ada yang harus dibersihkan sebelum publik:")
        for x in bad:
            print(" -", x)
        sys.exit(1)
    for test in sorted(out.glob("test_*.py")):
        r = subprocess.run([sys.executable, "-I", str(test)], cwd=out, text=True, capture_output=True)
        if r.returncode != 0:
            print(f"GAGAL, tes tidak lulus: {test.name}")
            print((r.stdout + r.stderr)[-800:])
            sys.exit(1)
    print(f"siap publik: {out}")
    print("tes lulus, tidak ada path pribadi atau token yang ikut")
    print("\nlangkah pemilik:")
    print(f"  cd {out}")
    print("  git init -b main && git add . && git commit -m \"initial commit\"")
    print("  gh repo create lontar --public --source=. --push")
    print("  # atau buat repo kosong di web, lalu: git remote add origin <url> && git push -u origin main")


if __name__ == "__main__":
    main()
