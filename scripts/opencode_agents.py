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
    meta = dict(l.split(": ", 1) for l in m[1].splitlines() if ": " in l)
    granted = {t.strip() for t in meta["tools"].split(",")}
    if "Write" in granted:
        granted.add("Edit")  # OpenCode's `edit` permission also governs write
    unknown = granted - TOOLS.keys()
    if unknown:
        sys.exit(f"unmapped tools: {sorted(unknown)}")
    desc = meta["description"].replace('"', '\\"')
    tools = "\n".join(f"  {oc}: {str(cc in granted).lower()}" for cc, oc in TOOLS.items())
    body = m[2].replace("${CLAUDE_PLUGIN_ROOT}/", "")  # paths become repo-root relative
    return f'---\ndescription: "{desc}"\nmode: subagent\ntools:\n{tools}\n---\n{body}'


def main():
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else ROOT / ".opencode/agents"
    out.mkdir(parents=True, exist_ok=True)
    files = sorted((ROOT / "agents").glob("*.md"))
    for f in files:
        (out / f.name).write_text(convert(f.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"{len(files)} agents -> {out}")


def selftest():
    s = convert('---\nname: x\ndescription: a "b"\ntools: Read, Bash\n---\nsee ${CLAUDE_PLUGIN_ROOT}/skills/y')
    assert "read: true" in s and "bash: true" in s and "write: false" in s and "edit: false" in s and "websearch: false" in s
    assert "mode: subagent" in s and "see skills/y" in s and "CLAUDE_PLUGIN_ROOT" not in s
    assert "edit: true" in convert('---\ndescription: d\ntools: Write\n---\n')
    assert 'description: "a \\"b\\""' in s


if __name__ == "__main__":
    selftest()
    main()
