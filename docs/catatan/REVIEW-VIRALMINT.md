# Tinjauan keamanan: openclaw-easy/ViralMint

Tanggal: 2026-12-10. Metode: baca-saja lewat `gh api` (metadata, rilis, kontributor, SECURITY.md, LEGAL.md, README, daftar berkas). Tidak ada yang diunduh atau dijalankan. Kode sumber (`backend/mcp/`, `backend/core/crypto.py`) belum dibaca. Dikerjakan sesi utama, bukan `security-engineer`.

## Profil

Edisi open source aplikasi ViralMint. Python (FastAPI), React, AGPL-3.0. Dibuat 2026-05-07, rilis terbaru v1.4.0 (2026-11-15), rilis Linux `.tar.gz` ada. Satu maintainer (332 commit, kontributor lain 2). Ada CI dan CodeQL. Bukan repo skills, melainkan aplikasi utuh.

Fitur: scout tren (YouTube, TikTok, Douyin), Whisper lokal, pemotong klip, video dari naskah, motion graphics, 22 alat edit, MCP server 69 tool, jembatan chat (Telegram, WhatsApp, Discord, Slack), memakai API key sendiri.

## Sejalan dengan aturan agensi

- Lokal. MCP di `127.0.0.1:16888`, token Bearer.
- Tidak ada tool MCP yang mengunggah atau memposting.
- `LEGAL.md` melarang mengunduh konten berhak cipta tanpa hak.
- Key tersimpan terenkripsi (Fernet). Ada kebijakan keamanan dengan cakupan jelas.

## Risiko

1. Tool MCP berbasis path membaca file di mesin tempat aplikasi jalan. README menyamakan token dengan kunci SSH. Butuh isolasi, sama seperti Concat.
2. Ada "LAN mode". Harus mati.
3. Tool unduh dan scout dari YouTube, TikTok, Douyin bisa melanggar aturan klip kreator berizin. Tidak boleh dipakai agen tanpa `creator-relations`.
4. Jembatan chat: kita sudah punya `telegram_bot.py`. WhatsApp lewat `neonize` (tidak resmi) berisiko akun diblokir. Jangan aktifkan.
5. Butuh API key Anthropic atau OpenAI (atau server lokal). Ikuti aturan rahasia agensi.
6. Satu maintainer, masih muda.

## Kecocokan kebutuhan

Alat edit: reframe, crop, speed, trim, subtitle, auto-zoom, silence removal, voice-over, motion graphics. Transisi, keyframe, dan filter warna tidak disebut di README. Concat lebih lengkap untuk itu. Kualitas caption bahasa Indonesia belum dicek.

## Putusan

Putusan ini berdasarkan README dan dokumen, bukan pembacaan kode. Tidak menutup celah efek, transisi, dan keyframe. Dipakai sebagai sumber ide (misalnya `auto-zoom`, `silence removal`), bukan dipasang. Kalau nanti dicoba: user OS terpisah atau container, LAN mode mati, messaging mati, tool unduh tidak dipakai.

## Belum diketahui

- Isi `backend/mcp/` (izin tulis, folder yang bisa diakses).
- Kualitas Whisper untuk bahasa Indonesia.
- Apakah 22 alat bisa dipakai tanpa seluruh aplikasi.
