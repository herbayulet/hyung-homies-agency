"""Convert agents/*.md (Claude Code format) to .opencode/agents/<slug>.md.

Usage: python scripts/opencode_agents.py [--out DIR]   (default: .opencode/agents)
Model is left unset: agents inherit the caller's model. Assign per role later.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Claude tool -> OpenCode tool. Unlisted tools must be set false, OpenCode enables all by default.
TOOLS = {"Read": "read", "Write": "write", "Edit": "edit", "Grep": "grep", "Glob": "glob",
         "Bash": "bash", "WebFetch": "webfetch", "WebSearch": "websearch"}


def convert(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        sys.exit("no frontmatter")
    meta = {}
    for l in m[1].splitlines():
        k, sep, v = l.partition(":")
        if not sep or l[0] in " \t" or v.strip() in (">", "|", ">-", "|-"):
            sys.exit(f"unsupported frontmatter line (multiline or malformed): {l!r}")
        meta[k.strip()] = v.strip()
    for k in ("description", "tools"):
        if not meta.get(k):
            sys.exit(f"frontmatter missing {k}")
    granted = {t.strip() for t in meta["tools"].split(",")}
    if "Write" in granted:
        granted.add("Edit")  # OpenCode's `edit` permission also governs write
    unknown = granted - TOOLS.keys()
    if unknown:
        sys.exit(f"unmapped tools: {sorted(unknown)}")
    desc = meta["description"]
    if len(desc) > 1 and desc[0] == desc[-1] and desc[0] in "\"'":
        desc = desc[1:-1]
    desc = desc.replace("\\", "\\\\").replace('"', '\\"')
    tools = "\n".join(f"  {oc}: {str(cc in granted).lower()}" for cc, oc in TOOLS.items())
    body = m[2].replace("${CLAUDE_PLUGIN_ROOT}/", "").replace("${CLAUDE_PLUGIN_ROOT}", ".")  # paths become repo-root relative
    return f'---\ndescription: "{desc}"\nmode: subagent\ntools:\n{tools}\n---\n{body}'


def main():
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else ROOT / ".opencode/agents"
    out.mkdir(parents=True, exist_ok=True)
    files = sorted((ROOT / "agents").glob("*.md"))
    for old in out.glob("*.md"):  # drop agents deleted or renamed in agents/
        if old.name not in {f.name for f in files}:
            old.unlink()
    for f in files:
        (out / f.name).write_text(convert(f.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"{len(files)} agents -> {out}")


def selftest():
    s = convert('---\nname: x\ndescription: a "b"\ntools: Read, Bash\n---\nsee ${CLAUDE_PLUGIN_ROOT}/skills/y')
    assert "read: true" in s and "bash: true" in s and "write: false" in s and "edit: false" in s and "websearch: false" in s
    assert "mode: subagent" in s and "see skills/y" in s and "CLAUDE_PLUGIN_ROOT" not in s
    assert "edit: true" in convert('---\ndescription: d\ntools: Write\n---\n')
    assert 'description: "x\\\\d"' in convert('---\ndescription: "x\\d"\ntools: Read\n---\n')
    for bad in ("description: >\n  x\ntools: Read", "description: d"):
        try:
            convert(f"---\n{bad}\n---\n"); assert 0
        except SystemExit:
            pass
    assert 'description: "a \\"b\\""' in s


if __name__ == "__main__":
    selftest()
    main()
