"""Bandingkan dua hasil eval: lulus, token input, output, dan waktu.

usage: python3 -I eval/compare.py baseline hemat
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "jobs" / "eval"


def load(label):
    p = ROOT / f"{label}.json"
    if not p.exists():
        sys.exit(f"hasil tidak ada: {p}")
    return {r["id"]: r for r in json.loads(p.read_text(encoding="utf-8"))}


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    a, b = load(sys.argv[1]), load(sys.argv[2])
    print(f"{'tugas':18} {'lulus':>11} {'input':>15} {'output':>13} {'detik':>11}")
    ta = tb = 0
    for tid in a:
        if tid not in b:
            continue
        x, y = a[tid], b[tid]
        ta += x["tokens"].get("input", 0)
        tb += y["tokens"].get("input", 0)
        print(f"{tid:18} {int(x['pass'])}->{int(y['pass']):<9} "
              f"{x['tokens'].get('input',0):>7}->{y['tokens'].get('input',0):<7} "
              f"{x['tokens'].get('output',0):>5}->{y['tokens'].get('output',0):<7} "
              f"{x['seconds']:>4}->{y['seconds']}")
    pa = sum(r["pass"] for r in a.values())
    pb = sum(r["pass"] for r in b.values())
    print(f"\nlulus {pa}/{len(a)} -> {pb}/{len(b)}")
    print(f"token input {ta} -> {tb} ({round((tb - ta) * 100 / ta, 1)}%)")


if __name__ == "__main__":
    main()
