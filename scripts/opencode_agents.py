"""Convert agents/*.md (Claude Code format) to .opencode/agents/<slug>.md.

Usage: python scripts/opencode_agents.py [--out DIR]   (default: .opencode/agents)
Output is native OpenCode V2 frontmatter: `permissions` rules, not the deprecated `tools` map.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Claude tool -> OpenCode permission action. Unlisted tools are denied; OpenCode allows all by default.
TOOLS = {"Read": "read", "Write": "edit", "Edit": "edit", "Grep": "grep", "Glob": "glob",
         "Bash": "shell", "WebFetch": "webfetch", "WebSearch": "websearch"}
# shortcut: every role on the cheap flash until the owner sets a daily budget, then move veto gates up
def model_for(slug):
    return "opencode-go/deepseek-v4.1-flash"


def convert(text, slug="x"):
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
        granted.add("Edit")
    unknown = granted - TOOLS.keys()
    if unknown:
        sys.exit(f"unmapped tools: {sorted(unknown)}")
    desc = meta["description"]
    if len(desc) > 1 and desc[0] == desc[-1] and desc[0] in "\"'":
        desc = desc[1:-1]
    desc = desc.replace("\\", "\\\\").replace('"', '\\"')
    actions = sorted(set(TOOLS.values()))
    allowed = {TOOLS[t] for t in granted}
    # Only deny what the role lacks; global and agent rules are last-match, so no broad allow here.
    denied = [oc for oc in actions if oc not in allowed]
    rules = [(oc, "*") for oc in denied]
    if "edit" in allowed:  # agents may change code, never the rules that bind them
        rules += [("edit", p) for p in (
            "agents/*.md", "skills/agency/references/**", "skills/agency/SKILL.md",
            "scripts/gerbang.py", "deploy/**", ".gitignore",
            "jobs/studio/studio.db", "jobs/studio/studio.json", "opencode.json")]
    permissions = "".join(f"  - action: {a}\n    resource: \"{r}\"\n    effect: deny\n" for a, r in rules)
    body = m[2].replace("${CLAUDE_PLUGIN_ROOT}/", "").replace("${CLAUDE_PLUGIN_ROOT}", ".")  # paths become repo-root relative
    return (f'---\ndescription: "{desc}"\nmode: subagent\nmodel: {model_for(slug)}\n'
            + (f'permissions:\n{permissions}' if permissions else "")
            + f'---\n{body}')


def main():
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else ROOT / ".opencode/agents"
    out.mkdir(parents=True, exist_ok=True)
    files = sorted((ROOT / "agents").glob("*.md"))
    for old in out.glob("*.md"):  # drop agents deleted or renamed in agents/
        if old.name not in {f.name for f in files}:
            old.unlink()
    for f in files:
        (out / f.name).write_text(convert(f.read_text(encoding="utf-8"), f.stem), encoding="utf-8")
    print(f"{len(files)} agents -> {out}")


def selftest():
    s = convert('---\nname: x\ndescription: a "b"\ntools: Read, Bash\n---\nsee ${CLAUDE_PLUGIN_ROOT}/skills/y')
    assert "effect: allow" not in s
    assert 'action: edit\n    resource: "*"\n    effect: deny' in s
    assert 'action: websearch\n    resource: "*"\n    effect: deny' in s
    assert "mode: subagent" in s and "see skills/y" in s and "CLAUDE_PLUGIN_ROOT" not in s
    assert "effect: edit" not in convert('---\ndescription: d\ntools: Write, Edit\n---\n')
    assert 'action: edit\n    resource: "agents/*.md"\n    effect: deny' in convert('---\ndescription: d\ntools: Write\n---\n')
    assert 'resource: "jobs/studio/studio.db"' in convert('---\ndescription: d\ntools: Write\n---\n')
    assert 'resource: "opencode.json"' in convert('---\ndescription: d\ntools: Write\n---\n')
    assert "model: opencode-go/deepseek-v4.1-flash" in convert('---\ndescription: d\ntools: Read\n---\n', "ceo")
    assert "model: opencode-go/deepseek-v4.1-flash" in convert('---\ndescription: d\ntools: Read\n---\n', "copywriter")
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
