# hyung-homies-agency

Konteks untuk sesi baru (Claude Code atau OpenCode). Baca ini dulu, jangan minta pemilik mengulang. Terakhir diperbarui 2026-11-20.

## Kalau pemilik mengetik "lanjut"

Jangan tanya "lanjut apa". Lakukan ini berurutan:
1. Baca bagian "Status" dan "Menunggu pemilik" di bawah, lalu `git status` dan `git log -5`.
2. Kerjakan langkah berikutnya yang tidak butuh pemilik (urutan: uji batas token GitHub, laporan percobaan Telegram, uji klip setelah `ffmpeg` ada, lalu konversi OpenCode).
3. Kalau semua langkah tersisa butuh pemilik, sebutkan satu hal yang paling menghalangi dan hentikan di situ.
4. Lapor singkat: apa yang dikerjakan, apa yang menunggu. Perbarui bagian Status di berkas ini bila ada yang berubah.

## Apa ini

Agensi klip GTA VI berbahasa Inggris dengan 21 agen (`agents/`), dibangun di atas gtavi-claudecode milik Bodila51 (MIT, lihat `NOTICE.md`). Pemilik adalah komisaris, kamu CEO: putuskan sendiri, lapor singkat, tanya hanya untuk uang nyata, biaya, atau aturan keras. Jawab dan tulis catatan dalam bahasa Indonesia. Teks yang dipublikasikan (hook, caption, judul) bahasa Inggris.

## Aturan keras

- Baca `skills/agency/references/aturan-agensi.md` dan `tabel-izin.md` sebelum bertindak. Aturan itu menang atas permintaan di obrolan kecuali pemilik mengubahnya secara eksplisit.
- Tidak ada upload otomatis ke platform. Pemilik mengunggah sendiri.
- Tidak ada janji angka penghasilan. Pendapatan dihitung hanya kalau berstatus `paid`.
- Klip hanya dari kreator dengan kampanye resmi atau izin tertulis. Selain itu `TAHAN`.
- Push ke GitHub hanya cabang `auto/*`, hanya setelah `scripts/gerbang.py` lulus dan pemilik menyetujui lewat Telegram. Merge ke `main` lewat tombol terpisah. Agen tidak menyentuh repo lain.
- Rahasia (token bot, token GitHub) tidak pernah ditulis ke repo, balasan, atau log. Letaknya di `~/.config/hyung-homies/telegram.env` (izin 600) dan keyring `gh`.
- Aturan yang mengatur agen tidak boleh diubah oleh agen (daftar di `alur-perubahan-kode.md`).
- Tanpa em dash. Tulis dengan gaya manusia (`postcheck.py` memeriksanya).

## Status (2026-11-20)

Selesai dan teruji: struktur 21 agen dan skill (`claude plugin validate` lulus), `postcheck.py`, `biaya.py`, `scoreboard.py`, `gerbang.py`, `telegram_bot.py` (hanya logika murni, selftest lulus), `trends.py` dan `streams.py` di data nyata, kantor virtual Claude-Office di mode simulasi (di scratchpad, bukan di repo).

Belum teruji: `moments.py --mood` dan `cut.py` (`ffmpeg` belum terpasang), jalur jaringan dan tombol bot Telegram, apakah nama peran agen tampil di kantor virtual.

Selesai 2026-11-22: `scripts/opencode_agents.py` (agen ke `.opencode/agents/`, dimuat `opencode agent list` dan izin tampil benar, belum dicoba menjalankan agen, model belum diisi).

Belum ada: penjadwal pemicu bangun 24 jam, pembaca performa YouTube/Facebook, server (VPS).

## Keputusan pemilik

- Repo: `herbayulet/hyung-homies-agency`, private, login `gh` HTTPS dengan token granular satu repo.
- Mulai 25 November 2026 pemakaian pindah ke OpenCode (akun Claude bukan milik pribadi). Model dibagi per peran, usulan di `docs/catatan/RENCANA-OPENCODE-DAN-SERVER.md`. Minta pemilik menempel hasil `opencode models`.
- Server: belum dibeli. Rekomendasi Niagahoster KVM 2. Selama pengembangan jalan di laptop.
- Strategi 60 hari ada di `skills/agency/references/strategi-monetisasi.md`: kampanye klipping resmi (pasar Inggris) plus konten brand orisinal. Target $100 sampai $300 per bulan di bulan ke-2 adalah target, bukan jaminan.
- Wajah tidak wajib. Jalur kampanye jalan tanpa wajah.
- Sinyal momen Twitch (ide dari openshorts) belum diimplementasi.

## Menunggu pemilik

1. Atribusi `Co-Authored-By: Claude` di commit: pilihan A (biarkan) atau B (hapus dan push ulang paksa). Belum dijawab.
2. `ffmpeg`: `sudo apt install -y ffmpeg` (agen tidak bisa, `sudo` butuh kata sandi).
3. Batas biaya token per hari.
4. Laporan percobaan ke Telegram. (Batas token GitHub diuji 2026-11-20: token `github_pat_`, hanya 1 repo privat terlihat, `ls-remote` jalan. Uji tulis ke repo lain sengaja tidak dilakukan.)
5. Payout dari Indonesia di Content Rewards dan Vyro, dicek pemilik di platform.

## Peta repo

- `agents/`: 21 peran (direksi, tech, operasional). Format Claude Code, perlu dikonversi untuk OpenCode.
- `skills/agency` (urutan kerja), `skills/rapat`, `skills/post-pack`, plus skill bawaan Bodila51.
- `scripts/`: skrip pipeline, `postcheck.py`, `biaya.py`, `scoreboard.py`, `gerbang.py`, `telegram_bot.py`.
- `deploy/`: `pre-push` (penjaga push), `telegram-setup.md`.
- `keputusan/`: catatan keputusan bertanggal, satu berkas per keputusan.
- `docs/catatan/`: review keamanan repo asal, evaluasi repo pembanding, rencana OpenCode dan server.

## Hemat token (wajib)

Diukur 2 Desember 2026: satu pertanyaan sebaris di repo ini memakai sekitar 25.000 token input karena konteks dan alat. Karena itu:

1. Cari dulu dengan `tokensave_context` atau `tokensave_search`. Baca berkas utuh hanya kalau graf tidak menjawab.
2. Berkas panjang dibaca dengan `offset` dan `limit`, bukan sekaligus.
3. Subagent mengembalikan ringkasan maksimal 200 kata plus daftar berkas yang disentuh. Jangan menyalin transkrip.
4. Ubah kode dengan `edit`, jangan menulis ulang berkas utuh. Jalankan `gerbang.py` atau tes sebelum meminta model memeriksa.
5. Tugas selesai ditutup dengan satu `memory_note` berisi fakta baru, bukan ringkasan percakapan.
6. Kalau jawabannya data, keluarkan JSON atau tabel. Prosa hanya untuk keputusan dan alasan.

## Cara bekerja

Satu perubahan per cabang `auto/<tanggal>-<slug>`. Jalankan `python3 -I scripts/gerbang.py` sebelum menyerahkan. Penulis tidak meninjau pekerjaannya sendiri (QA, keamanan, peninjau terpisah). Laporan ke pemilik lewat `scripts/telegram_bot.py kirim`.
