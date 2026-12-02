# Portable agent memory

One local memory that several assistants can read: Claude Desktop, OpenCode, Cursor, Zed, and anything else that speaks MCP. Python standard library only. No cloud, no account, no API key.

## What it does

- Stores notes in one SQLite file with full-text search.
- Serves them to assistants through a local MCP server over stdio.
- Imports your existing beans-memory notes.
- Exports a public-safe Markdown and JSONL copy that you can commit or move to another machine.
- Runs on Linux, macOS, and Windows with Python 3.10 or newer.

## Install

```bash
git clone <your-fork-or-repo> agent-harness
cd agent-harness
python3 harness/memory.py init
```

Windows: use `python` instead of `python3`.

Default database: `~/.agent-harness/memory.db` (`%USERPROFILE%\.agent-harness\memory.db` on Windows). Change it with the `AGENT_HARNESS_HOME` environment variable.

## Use from the terminal

```bash
python3 harness/memory.py add "Decision: publish on Tuesdays" --tags posting --project drama
python3 harness/memory.py add "Client prefers shorts" --project drama --visibility public
python3 harness/memory.py search "publish"
python3 harness/memory.py list --limit 20
python3 harness/memory.py get 12
python3 harness/memory.py stats
```

## Connect an assistant (MCP)

The server command is:

```
python3 /absolute/path/to/agent-harness/harness/memory.py serve
```

Use an absolute path. On Windows use `python` and forward slashes or escaped backslashes.

### Claude Desktop

Edit `claude_desktop_config.json`:

- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "memory": {
      "command": "python3",
      "args": ["/absolute/path/to/agent-harness/harness/memory.py", "serve"]
    }
  }
}
```

Restart Claude Desktop. Four tools appear: `memory_add`, `memory_search`, `memory_get`, `memory_stats`.

### OpenCode

Add to `~/.config/opencode/opencode.jsonc`:

```jsonc
{
  "mcp": {
    "memory": {
      "type": "local",
      "command": ["python3", "/absolute/path/to/agent-harness/harness/memory.py", "serve"]
    }
  }
}
```

### Cursor and Zed

Both accept the same MCP stdio command. Add it where their MCP settings live: Cursor `~/.cursor/mcp.json`, Zed `settings.json` under `context_servers`.

### ChatGPT desktop

ChatGPT desktop connects to remote MCP endpoints, not local stdio processes. Two options:

1. Use the Markdown export and paste it into the conversation.
2. Put a small remote bridge in front of this server later. Not included here.

## Import from beans-memory

If you already use the beans-memory plugin for OpenCode:

```bash
python3 harness/memory.py import-beans
python3 harness/memory.py import-beans --db /custom/path/memory.db --project myproject
```

The database is opened read-only. Duplicates are skipped by content hash.

## Export safely

```bash
python3 harness/memory.py export --out ./memori
```

Only notes marked `--visibility public` are exported by default. That produces `catatan.md` for humans and `catatan.jsonl` for re-import.

To export everything (local backup only, never publish):

```bash
python3 harness/memory.py export --out ./backup --all
```

Import anywhere:

```bash
python3 harness/memory.py import-jsonl ./memori/catatan.jsonl
```

## Privacy

- Everything stays on your machine. No telemetry.
- Notes are private unless you pass `--visibility public`.
- Export refuses nothing, so check the folder before committing it. The command prints how many notes went out.
- Do not commit `memory.db`. It is binary and may hold private notes.

## Troubleshooting

- `no such module: mcp` never appears: this server does not need the MCP SDK.
- Tools do not appear: use an absolute path, restart the app, and check that `python3` is the same interpreter that can run the command in a terminal.
- Empty search: try a shorter query. Search uses full-text matching, then falls back to substring matching.
- Windows path errors: wrap the script path in forward slashes, for example `C:/tools/agent-harness/harness/memory.py`.

## Test

```bash
python3 harness/test_memory.py
```

The test creates a temporary database, adds notes, checks duplicate handling, verifies that private notes stay out of the export, and exercises the MCP handshake.
