# Ingatan agen portabel

Satu ingatan lokal yang bisa dibaca beberapa asisten sekaligus: Claude Desktop, OpenCode, Cursor, Zed, dan apa pun yang mendukung MCP. Hanya memakai pustaka bawaan Python. Tanpa cloud, tanpa akun, tanpa kunci API.

## Fungsinya

- Menyimpan catatan dalam satu berkas SQLite dengan pencarian teks penuh.
- Menyajikannya ke asisten lewat server MCP lokal (stdio).
- Mengimpor catatan beans-memory yang sudah ada.
- Mengekspor salinan aman untuk publik dalam bentuk Markdown dan JSONL, bisa di-commit atau dipindah ke mesin lain.
- Jalan di Linux, macOS, dan Windows dengan Python 3.10 ke atas.

## Pasang

```bash
git clone <repo-kamu> agent-harness
cd agent-harness
python3 harness/memory.py init
```

Di Windows pakai `python`, bukan `python3`.

Basis data bawaan: `~/.agent-harness/memory.db` (`%USERPROFILE%\.agent-harness\memory.db` di Windows). Ubah dengan variabel lingkungan `AGENT_HARNESS_HOME`.

## Pakai dari terminal

```bash
python3 harness/memory.py add "Keputusan: terbit tiap Selasa" --tags posting --project drama
python3 harness/memory.py add "Klien lebih suka video pendek" --project drama --visibility public
python3 harness/memory.py search "terbit"
python3 harness/memory.py list --limit 20
python3 harness/memory.py get 12
python3 harness/memory.py stats
```

## Sambungkan ke asisten (MCP)

Perintah servernya:

```
python3 /path/penuh/agent-harness/harness/memory.py serve
```

Pakai path absolut. Di Windows pakai `python` dan garis miring depan atau backslash yang di-escape.

### Claude Desktop

Edit `claude_desktop_config.json`:

- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "memory": {
      "command": "python3",
      "args": ["/path/penuh/agent-harness/harness/memory.py", "serve"]
    }
  }
}
```

Tutup dan buka ulang Claude Desktop. Empat alat muncul: `memory_add`, `memory_search`, `memory_get`, `memory_stats`.

### OpenCode

Tambahkan ke `~/.config/opencode/opencode.jsonc`:

```jsonc
{
  "mcp": {
    "memory": {
      "type": "local",
      "command": ["python3", "/path/penuh/agent-harness/harness/memory.py", "serve"]
    }
  }
}
```

### Cursor dan Zed

Keduanya menerima perintah MCP stdio yang sama. Tambahkan di tempat pengaturan MCP masing-masing: Cursor `~/.cursor/mcp.json`, Zed `settings.json` bagian `context_servers`.

### ChatGPT desktop

ChatGPT desktop menyambung ke MCP jarak jauh, bukan proses lokal. Dua pilihan:

1. Pakai hasil ekspor Markdown, tempel ke percakapan.
2. Pasang jembatan jarak jauh di depan server ini nanti. Belum disertakan di sini.

## Impor dari beans-memory

Kalau kamu memakai plugin beans-memory untuk OpenCode:

```bash
python3 harness/memory.py import-beans
python3 harness/memory.py import-beans --db /path/lain/memory.db --project proyekku
```

Basis data dibuka hanya-baca. Duplikat dilewati berdasarkan hash isi.

## Ekspor dengan aman

```bash
python3 harness/memory.py export --out ./memori
```

Bawaannya hanya mengekspor catatan bertanda `--visibility public`. Hasilnya `catatan.md` untuk manusia dan `catatan.jsonl` untuk impor ulang.

Untuk mengekspor semua (hanya untuk cadangan lokal, jangan dipublikasikan):

```bash
python3 harness/memory.py export --out ./cadangan --all
```

Impor di mesin lain:

```bash
python3 harness/memory.py import-jsonl ./memori/catatan.jsonl
```

## Privasi

- Semua tersimpan di mesinmu. Tidak ada telemetri.
- Catatan bersifat privat kecuali diberi `--visibility public`.
- Periksa folder hasil ekspor sebelum commit. Perintahnya menampilkan jumlah catatan yang keluar.
- Jangan commit `memory.db`. Bentuknya biner dan bisa memuat catatan pribadi.

## Kalau ada masalah

- Alat tidak muncul: pakai path absolut, tutup buka ulang aplikasi, dan pastikan `python3` yang dipakai sama dengan yang jalan di terminal.
- Pencarian kosong: coba kata yang lebih pendek. Pencarian memakai teks penuh, lalu jatuh ke pencocokan sebagian.
- Error path di Windows: tulis path dengan garis miring depan, misalnya `C:/tools/agent-harness/harness/memory.py`.

## Uji

```bash
python3 harness/test_memory.py
```

Tes membuat basis data sementara, menambah catatan, memeriksa duplikat, memastikan catatan privat tidak ikut ekspor, dan menguji jabat tangan MCP.
