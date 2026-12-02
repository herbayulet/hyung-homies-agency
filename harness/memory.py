"""Ingatan portabel: satu basis data, dipakai banyak asisten.

Jalan di Linux, macOS, dan Windows. Hanya memakai pustaka bawaan Python 3.10+.

usage:
  python3 harness/memory.py init
  python3 harness/memory.py add "Keputusan: pakai Flow untuk video" --tags flow,biaya --project drama
  python3 harness/memory.py search "biaya flow" [--project drama] [--tag flow] [--limit 5]
  python3 harness/memory.py list [--limit 20]
  python3 harness/memory.py get 12
  python3 harness/memory.py stats
  python3 harness/memory.py import-beans [--db PATH] [--project NAMA]
  python3 harness/memory.py export --out harness/memori [--all]
  python3 harness/memory.py import-jsonl harness/memori/catatan.jsonl
  python3 harness/memory.py serve            # MCP stdio, untuk Claude Desktop, OpenCode, Cursor

Lokasi basis data: $AGENT_HARNESS_HOME/memory.db, bawaan ~/.agent-harness/memory.db
"""
import argparse, hashlib, json, os, sqlite3, sys
from datetime import datetime, timezone
from pathlib import Path

HOME = Path(os.environ.get("AGENT_HARNESS_HOME", Path.home() / ".agent-harness"))
DB = HOME / "memory.db"
MCP_VERSION = "2025-06-18"

SCHEMA = """
CREATE TABLE IF NOT EXISTS notes (
  id INTEGER PRIMARY KEY,
  project TEXT NOT NULL DEFAULT '',
  kind TEXT NOT NULL DEFAULT 'note',
  title TEXT NOT NULL,
  body TEXT NOT NULL,
  tags TEXT NOT NULL DEFAULT '',
  source TEXT NOT NULL DEFAULT 'manual',
  confidence INTEGER NOT NULL DEFAULT 3,
  visibility TEXT NOT NULL DEFAULT 'private',
  content_hash TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE UNIQUE INDEX IF NOT EXISTS notes_hash ON notes(content_hash);
CREATE VIRTUAL TABLE IF NOT EXISTS notes_fts USING fts5(title, body, tags, content='notes', content_rowid='id');
CREATE TRIGGER IF NOT EXISTS notes_ai AFTER INSERT ON notes BEGIN
  INSERT INTO notes_fts(rowid, title, body, tags) VALUES (new.id, new.title, new.body, new.tags);
END;
CREATE TRIGGER IF NOT EXISTS notes_ad AFTER DELETE ON notes BEGIN
  INSERT INTO notes_fts(notes_fts, rowid, title, body, tags) VALUES('delete', old.id, old.title, old.body, old.tags);
END;
CREATE TRIGGER IF NOT EXISTS notes_au AFTER UPDATE ON notes BEGIN
  INSERT INTO notes_fts(notes_fts, rowid, title, body, tags) VALUES('delete', old.id, old.title, old.body, old.tags);
  INSERT INTO notes_fts(rowid, title, body, tags) VALUES (new.id, new.title, new.body, new.tags);
END;
"""


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def connect(path=DB):
    path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    return con


def digest(title, body):
    return hashlib.sha256(f"{title}\n{body}".encode("utf-8")).hexdigest()[:16]


def put(con, body, title="", project="", tags="", kind="note", source="manual",
        confidence=3, visibility="private"):
    body = (body or "").strip()
    if not body:
        raise ValueError("isi catatan kosong")
    title = (title or body.splitlines()[0])[:120]
    h = digest(title, body)
    if con.execute("select 1 from notes where content_hash=?", (h,)).fetchone():
        return None
    cur = con.execute(
        "insert into notes(project,kind,title,body,tags,source,confidence,visibility,content_hash,created_at,updated_at)"
        " values(?,?,?,?,?,?,?,?,?,?,?)",
        (project, kind, title, body, tags, source, confidence, visibility, h, now(), now()))
    con.commit()
    return cur.lastrowid


def search(con, q, project="", tag="", limit=10, public_only=False):
    where, args = [], []
    if project:
        where.append("n.project = ?")
        args.append(project)
    if tag:
        where.append("(',' || n.tags || ',') like ?")
        args.append(f"%,{tag},%")
    if public_only:
        where.append("n.visibility = 'public'")
    base = "select n.* from notes n"
    if q:
        base = "select n.* from notes_fts f join notes n on n.id = f.rowid"
        where.insert(0, "notes_fts match ?")
        args.insert(0, q)
    sql = base + (" where " + " and ".join(where) if where else "") + " order by n.id desc limit ?"
    args.append(limit)
    try:
        return con.execute(sql, args).fetchall()
    except sqlite3.OperationalError:
        # kueri FTS tidak sah: jatuh ke pencarian biasa
        like = f"%{q}%"
        sql = ("select * from notes where (title like ? or body like ? or tags like ?)"
               + (" and project = ?" if project else "") + " order by id desc limit ?")
        a = [like, like, like] + ([project] if project else []) + [limit]
        return con.execute(sql, a).fetchall()


def row_dict(r):
    return {k: r[k] for k in r.keys()}


def fmt(r):
    tags = f" [{r['tags']}]" if r["tags"] else ""
    vis = "" if r["visibility"] == "private" else " (public)"
    body = r["body"][:200]
    head = r["title"]
    if body.startswith(head):
        body = body[len(head):].lstrip(" .:-")[:200]
    lines = [f"#{r['id']} {r['created_at'][:10]} {r['project'] or '-'}{tags}{vis}", f"  {head}"]
    if body:
        lines.append(f"  {body}")
    return "\n".join(lines)


def import_beans(con, db_path, project=""):
    p = Path(db_path).expanduser()
    if not p.exists():
        sys.exit(f"basis data beans-memory tidak ada: {p}")
    src = sqlite3.connect(f"file:{p}?mode=ro", uri=True)
    src.row_factory = sqlite3.Row
    added = skipped = 0
    for r in src.execute("select * from observations order by id"):
        title = (r["title"] or "").strip() or (r["body"] or "")[:80]
        body = (r["body"] or "").strip()
        if not body:
            skipped += 1
            continue
        tags = ",".join(x for x in (r["concepts"] or "").split(",") if x.strip())
        nid = put(con, body, title=title, project=project or r["project"] or "",
                  tags=tags, kind="note", source="beans", visibility="private")
        if nid:
            added += 1
        else:
            skipped += 1
    return added, skipped


def export(con, out_dir, include_private=False):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    rows = con.execute("select * from notes" + ("" if include_private else " where visibility='public'")
                       + " order by id").fetchall()
    jsonl = out / "catatan.jsonl"
    with jsonl.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(row_dict(r), ensure_ascii=False) + "\n")
    md = out / "catatan.md"
    with md.open("w", encoding="utf-8") as f:
        f.write("# Catatan\n\n")
        for r in rows:
            f.write(f"## {r['title']}\n\n")
            f.write(f"- proyek: {r['project'] or '-'}\n- tag: {r['tags'] or '-'}\n")
            f.write(f"- tanggal: {r['created_at']}\n\n{r['body']}\n\n")
    return len(rows), md, jsonl


def import_jsonl(con, path):
    added = skipped = 0
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        nid = put(con, d.get("body", ""), title=d.get("title", ""), project=d.get("project", ""),
                  tags=d.get("tags", ""), kind=d.get("kind", "note"),
                  source=d.get("source", "import"), confidence=int(d.get("confidence", 3)),
                  visibility=d.get("visibility", "private"))
        added += 1 if nid else 0
        skipped += 0 if nid else 1
    return added, skipped


# ---------- MCP stdio ----------

TOOLS = [
    {"name": "memory_add",
     "description": "Simpan satu catatan ke ingatan lokal.",
     "inputSchema": {"type": "object", "properties": {
         "body": {"type": "string"}, "title": {"type": "string"}, "project": {"type": "string"},
         "tags": {"type": "string"}, "kind": {"type": "string"}, "visibility": {"type": "string"}},
         "required": ["body"]}},
    {"name": "memory_search",
     "description": "Cari catatan. Pakai sebelum membaca ulang berkas.",
     "inputSchema": {"type": "object", "properties": {
         "query": {"type": "string"}, "project": {"type": "string"}, "tag": {"type": "string"},
         "limit": {"type": "integer"}}, "required": ["query"]}},
    {"name": "memory_get",
     "description": "Ambil satu catatan berdasarkan id.",
     "inputSchema": {"type": "object", "properties": {"id": {"type": "integer"}}, "required": ["id"]}},
    {"name": "memory_stats",
     "description": "Ringkasan jumlah catatan.",
     "inputSchema": {"type": "object", "properties": {}}},
]


def mcp_call(name, args):
    con = connect()
    if name == "memory_add":
        nid = put(con, args.get("body", ""), title=args.get("title", ""), project=args.get("project", ""),
                  tags=args.get("tags", ""), kind=args.get("kind", "note"),
                  visibility=args.get("visibility", "private"))
        return {"content": [{"type": "text", "text": f"tersimpan #{nid}" if nid else "sudah ada, dilewati"}]}
    if name == "memory_search":
        rows = search(con, args.get("query", ""), project=args.get("project", ""),
                      tag=args.get("tag", ""), limit=int(args.get("limit", 10)))
        text = "\n\n".join(fmt(r) for r in rows) or "tidak ada hasil"
        return {"content": [{"type": "text", "text": text}]}
    if name == "memory_get":
        r = con.execute("select * from notes where id=?", (int(args.get("id", 0)),)).fetchone()
        return {"content": [{"type": "text", "text": json.dumps(row_dict(r), ensure_ascii=False) if r else "tidak ada"}]}
    if name == "memory_stats":
        n = con.execute("select count(*) from notes").fetchone()[0]
        pub = con.execute("select count(*) from notes where visibility='public'").fetchone()[0]
        return {"content": [{"type": "text", "text": f"{n} catatan, {pub} publik"}]}
    raise ValueError(f"tool tidak dikenal: {name}")


def serve():
    """MCP stdio: satu pesan JSON-RPC per baris, sesuai transport stdio MCP."""
    con = connect()
    con.close()
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        mid = msg.get("id")
        method = msg.get("method", "")
        if mid is None:
            continue
        if method == "initialize":
            result = {"protocolVersion": MCP_VERSION, "capabilities": {"tools": {}},
                      "serverInfo": {"name": "agent-harness-memory", "version": "0.1.0"}}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            p = msg.get("params") or {}
            result = mcp_call(p.get("name", ""), p.get("arguments") or {})
        elif method == "ping":
            result = {}
        else:
            print(json.dumps({"jsonrpc": "2.0", "id": mid,
                              "error": {"code": -32601, "message": f"method tidak dikenal: {method}"}}),
                  flush=True)
            continue
        print(json.dumps({"jsonrpc": "2.0", "id": mid, "result": result}, ensure_ascii=False), flush=True)


# ---------- CLI ----------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd")
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--title", default="")
    ap.add_argument("--project", default="")
    ap.add_argument("--tags", default="")
    ap.add_argument("--kind", default="note")
    ap.add_argument("--confidence", type=int, default=3)
    ap.add_argument("--visibility", default="private", choices=["private", "public"])
    ap.add_argument("--tag", default="")
    ap.add_argument("--limit", type=int, default=10)
    ap.add_argument("--db", default=str(Path.home() / ".local/share/beans-memory/memory.db"))
    ap.add_argument("--out", default="harness/memori")
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()

    if a.cmd == "init":
        connect().close()
        print(f"basis data siap: {DB}")
        return
    if a.cmd == "add":
        nid = put(connect(), a.arg or "", title=a.title, project=a.project, tags=a.tags,
                  kind=a.kind, confidence=a.confidence, visibility=a.visibility)
        print(f"tersimpan #{nid}" if nid else "sudah ada, dilewati")
        return
    if a.cmd == "search":
        for r in search(connect(), a.arg or "", project=a.project, tag=a.tag, limit=a.limit):
            print(fmt(r))
        return
    if a.cmd == "list":
        for r in connect().execute("select * from notes order by id desc limit ?", (a.limit,)):
            print(fmt(r))
        return
    if a.cmd == "get":
        r = connect().execute("select * from notes where id=?", (int(a.arg or 0),)).fetchone()
        print(json.dumps(row_dict(r), ensure_ascii=False, indent=1) if r else "tidak ada")
        return
    if a.cmd == "stats":
        con = connect()
        n = con.execute("select count(*) from notes").fetchone()[0]
        pub = con.execute("select count(*) from notes where visibility='public'").fetchone()[0]
        proj = con.execute("select count(distinct project) from notes where project != ''").fetchone()[0]
        print(f"{n} catatan, {pub} publik, {proj} proyek, basis data {DB}")
        return
    if a.cmd == "import-beans":
        added, skipped = import_beans(connect(), a.db, project=a.project)
        print(f"impor selesai: {added} ditambah, {skipped} dilewati")
        return
    if a.cmd == "export":
        n, md, jsonl = export(connect(), a.out, include_private=a.all)
        print(f"{n} catatan diekspor ke {md} dan {jsonl}")
        return
    if a.cmd == "import-jsonl":
        added, skipped = import_jsonl(connect(), a.arg or "")
        print(f"impor selesai: {added} ditambah, {skipped} dilewati")
        return
    if a.cmd == "serve":
        serve()
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
