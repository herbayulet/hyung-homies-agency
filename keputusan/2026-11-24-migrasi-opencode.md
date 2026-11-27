# Migrasi ke OpenCode V2

Tanggal: 2026-11-24. Pemilik memutuskan pindah dari Claude Code ke OpenCode sekarang, bukan menunggu 25 November.

## Yang diputuskan

- OpenCode V2 (v2.4.1) jadi lingkungan kerja utama. Claude Code tetap bisa membaca berkas yang sama.
- Semua agen memakai `opencode-go/deepseek-v4.1-flash` untuk sementara. Peran gerbang dan direksi belum dinaikkan ke model kuat karena batas biaya harian belum ditetapkan dan token mingguan pemilik hampir habis.
- Tidak ada agen yang dijalankan saat migrasi. Verifikasi memakai perintah yang tidak memanggil model.

## Alasan

- `CLAUDE.md` dibaca OpenCode sebagai cadangan, tapi nama resminya `AGENTS.md`. Dipakai symlink supaya isi hanya satu berkas.
- Skill tidak dibaca dari `skills/` secara otomatis. Ditambahkan `skills: ["./skills"]` di `opencode.json` supaya tidak perlu salin 19 folder.
- Frontmatter lama `tools:` adalah format V1 yang sudah deprecated. Konverter diubah menulis `permissions:` V2 dan kunci `model:`.
- Aturan keras yang tadinya hanya teks dipindah sebagian ke izin OpenCode, tanpa prompt berulang: tolak baca `.env`, `~/.ssh`, `~/.config/hyung-homies`; tolak `sudo`, `git push`, `gh`; subagen tidak boleh mengedit berkas aturan.
- Semua `effect: ask` dihapus. Perilaku harus pasti: diizinkan atau ditolak, supaya pemilik tidak memilih berulang kali.

## Verifikasi

- `python3 -I scripts/opencode_agents.py` menghasilkan 21 berkas di `.opencode/agents/`.
- `opencode debug agents` memuat 21 agen dengan model `opencode-go/deepseek-v4.1-flash` dan izin hasil konversi.
- `opencode debug config` membaca `skills: ["./skills"]` dan aturan izin proyek.
- Selftest konverter lulus lewat `scripts/gerbang.py`.

## Belum diuji

- Satu pun agen belum dijalankan di OpenCode. Kepatuhan gerbang, pemanggilan `subagent`, dan pembacaan skill baru terbukti setelah satu tugas kecil dijalankan.
- Nama peran di kantor virtual masih `OpenCode agent` (batasan plugin Claude-Office).

## tokensave

- Dipilih tokensave, bukan graphify, karena indeksnya lokal dan tidak memanggil model. Graphify di `graphify-out/` sudah basi sejak 20 November dan membangun ulang butuh token.
- `tokensave install --agent opencode --local` menambahkan MCP server dan aturan prompt. Semua action `tokensave_*` diizinkan tanpa prompt.
- Indeks proyek ada di `.tokensave/`, di-gitignore. Perlu `tokensave init` atau `sync` agar graf mengikuti perubahan terakhir.

## Langkah berikutnya

1. Pemilik menetapkan batas biaya token harian.
2. Jalankan satu tugas kecil dengan satu agen murah, lalu catat biaya nyata.
3. Naikkan peran gerbang ke model kuat hanya setelah biaya terukur.
