"""Lint clip copy for AI tells and risky claims.

usage: python postcheck.py copy.md [--platform all|tiktok|shorts|facebook]
       python postcheck.py --selftest
exit 1 on any hard finding, 0 otherwise (warnings do not fail).
"""
import argparse, re, sys

HARD = [
    (r"[—–]|\s--\s", "em/en dash"),
    (r"\b(unlock|elevate|delve|seamless(ly)?|game[- ]?changer|next[- ]level|cutting[- ]edge|revolutionary|"
     r"testament|journey|effortless(ly)?|ultimate|supercharge)\b", "empty AI vocabulary"),
    (r"\b(honestly\?|let'?s be honest|here'?s the thing|real talk)", "fake-candid opener"),
    (r"\b(let'?s dive in|without further ado|here'?s what you need to know)\b", "signposting"),
    (r"\b(i hope this helps|let me know if)\b", "chatbot closer"),
    (r"\bnot (just|only) [^.!?]{1,40}, (it'?s|but)\b", "negative parallelism"),
    (r"\b(leak(ed|s)?|early access|free download|free copy|guaranteed|get rich|make \$?\d+)\b", "banned claim (leak, piracy, income)"),
]
WARN_CAPS = re.compile(r"(?:\b[A-Z]{2,}\b[\s,!?.]*){3,}")
LABEL = re.compile(r"^\s*(Hook[ A-Z]*|Caption \((\w+)\)|Title|Hashtags|Credit)\s*:\s*(.*)$", re.I)


def check(text, platform="all"):
    hard, warn = [], []
    for i, line in enumerate(text.splitlines(), 1):
        for pat, name in HARD:
            if re.search(pat, line, re.I):
                hard.append((i, name, line.strip()[:80]))
        if WARN_CAPS.search(line):
            warn.append((i, "all-caps run", line.strip()[:80]))
        m = LABEL.match(line)
        if not m:
            continue
        label, plat, body = m.group(1).lower(), (m.group(2) or "").lower(), m.group(3)
        if platform != "all" and plat and plat != platform:
            continue
        if label.startswith("hook") and len(body.split()) > 12:
            warn.append((i, "hook over 12 words", body[:60]))
        if label == "title" and len(body) > 100:
            hard.append((i, "title over 100 characters", body[:60]))
        if label == "hashtags" and len(re.findall(r"#\w+", body)) > 5:
            warn.append((i, "more than 5 hashtags", body[:60]))
        if label == "credit" and not body.strip():
            hard.append((i, "empty credit", ""))
    return hard, warn


def selftest():
    bad = "Hook: Honestly? This is a game-changer — unlock it\nTitle: " + "x" * 101
    h, _ = check(bad)
    names = {n for _, n, _ in h}
    assert {"em/en dash", "empty AI vocabulary", "fake-candid opener", "title over 100 characters"} <= names, names
    good = "Hook: He parks the car, then the whole street explodes\nCredit: IShowSpeed, https://youtu.be/x"
    assert check(good) == ([], []), check(good)
    assert check("Hook: one two three four five six seven eight nine ten eleven twelve thirteen")[1]
    print("postcheck selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?"); ap.add_argument("--platform", default="all")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.file:
        ap.error("file required")
    hard, warn = check(open(a.file, encoding="utf-8").read(), a.platform)
    for i, n, s in hard:
        print(f"FAIL line {i}: {n}: {s}")
    for i, n, s in warn:
        print(f"warn line {i}: {n}: {s}")
    print(f"{len(hard)} fail, {len(warn)} warn")
    sys.exit(1 if hard else 0)


if __name__ == "__main__":
    main()
