# Lontar

**One local memory for every AI assistant.** Claude Desktop, OpenCode, Cursor, Zed, and anything else that speaks MCP can read and write the same notes.

No cloud. No account. No API key. Python standard library only.

[![test](https://github.com/herbayulet/lontar/actions/workflows/test.yml/badge.svg)](https://github.com/herbayulet/lontar/actions/workflows/test.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776ab.svg)](https://www.python.org/downloads/)

Bahasa Indonesia: [README.id.md](README.id.md)

## The problem

Every assistant keeps its own memory. Claude remembers one thing, ChatGPT another, your editor a third. You repeat yourself, and the context you built last month is gone.

## The fix

One SQLite file on your machine, served to every assistant through a local MCP server.

- **Search that works.** Full-text search, not substring guessing.
- **Private by default.** Each note is `private` unless you mark it `public`.
- **Safe export.** One command produces Markdown for humans and JSONL for re-import. Private notes never leave.
- **No lock-in.** Plain SQLite, plain Markdown, plain JSON. Read it with any tool.
- **No dependencies.** No pip install, no virtualenv. Python 3.10 or newer.

## Quick start

```bash
git clone https://github.com/herbayulet/lontar
cd lontar
python3 memory.py init
python3 memory.py add "Decision: publish on Tuesdays" --tags posting --project drama
python3 memory.py search "publish"
```

Windows: use `python` instead of `python3`.

That is it. Your notes live in `~/.agent-harness/memory.db` (`%USERPROFILE%\.agent-harness\memory.db` on Windows).

## Connect an assistant

Server command:

```
python3 /absolute/path/to/lontar/memory.py serve
```

### Claude Desktop

Edit `claude_desktop_config.json`:

- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "memory": {
      "command": "python3",
      "args": ["/absolute/path/to/lontar/memory.py", "serve"]
    }
  }
}
```

Restart Claude Desktop. Four tools appear: `memory_add`, `memory_search`, `memory_get`, `memory_stats`.

### OpenCode

In `~/.config/opencode/opencode.jsonc`:

```jsonc
{
  "mcp": {
    "memory": {
      "type": "local",
      "command": ["python3", "/absolute/path/to/lontar/memory.py", "serve"]
    }
  }
}
```

### Cursor and Zed

Same stdio command. Cursor: `~/.cursor/mcp.json`. Zed: `settings.json`, section `context_servers`.

### ChatGPT desktop

ChatGPT desktop talks to remote MCP endpoints, not local processes. For now, export Markdown and paste it into the chat. A small HTTP bridge is on the roadmap.

### Remote assistants (HTTP)

```bash
python3 memory.py serve --http
```

It prints the URL and a token. The token is stored in `~/.agent-harness/http_token` and must be sent as `Authorization: Bearer <token>`. It binds to `127.0.0.1` only, so nothing is exposed to your network by default.

ChatGPT desktop cannot reach localhost. To use it, put a public HTTPS tunnel in front of this server (for example `cloudflared tunnel --url http://127.0.0.1:8765`), then register that HTTPS URL as a connector with the bearer token.

## Platforms

| | Linux | macOS | Windows |
|---|---|---|---|
| Tested in CI | yes | yes | yes |
| Python 3.10+ | yes | yes | yes |
| MCP stdio | yes | yes | yes |

## Everyday commands

```bash
python3 memory.py add "text" --tags a,b --project work --visibility public
python3 memory.py search "query" --project work --limit 5
python3 memory.py list --limit 20
python3 memory.py get 12
python3 memory.py stats
```

## Migrate from beans-memory

Already using the beans-memory plugin for OpenCode?

```bash
python3 memory.py import-beans
```

The database is opened read-only, duplicates are skipped by content hash.

## Export

```bash
python3 memory.py export --out ./memory
```

Produces `catatan.md` and `catatan.jsonl` with public notes only.

```bash
python3 memory.py export --out ./backup --all     # local backup, do not publish
python3 memory.py import-jsonl ./memory/catatan.jsonl
```

## Privacy

- Everything stays on your machine. No telemetry.
- Notes are private unless marked `public`.
- Do not commit `memory.db`. Binary, and it may hold private notes.
- Check the export folder before you push it anywhere.

## Roadmap

- Tag filters and saved searches.
- Optional embedding search that still runs offline.
- A one-file installer for people who never open a terminal.

## Test

```bash
python3 test_memory.py
```

The same test runs on Linux, macOS, and Windows in CI.

## License

MIT.
