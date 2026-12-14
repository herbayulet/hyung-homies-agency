# hyung-homies-agency

Konteks untuk sesi baru (Claude Code atau OpenCode). Baca ini dulu, jangan minta pemilik mengulang. Terakhir diperbarui 2026-11-24.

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
- Posting dan penjadwalan diserahkan ke agen sejak 2026-11-25 (lihat `keputusan/2026-11-25-posting-otomatis.md`). Syarat: klip hanya terbit kalau `check.py` PASS, `postcheck.py` lulus, hak bersih, dan tidak ada veto `creator-relations` atau `creative-director`. Gagal satu gerbang berarti tidak terbit plus laporan ke Telegram. Login dan token platform tetap milik pemilik.
- Tidak ada janji angka penghasilan. Pendapatan dihitung hanya kalau berstatus `paid`.
- Klip hanya dari kreator dengan kampanye resmi atau izin tertulis. Selain itu `TAHAN`.
- Push ke GitHub hanya cabang `auto/*`, hanya setelah `scripts/gerbang.py` lulus dan pemilik menyetujui lewat Telegram. Merge ke `main` lewat tombol terpisah. Agen tidak menyentuh repo lain.
- Rahasia (token bot, token GitHub) tidak pernah ditulis ke repo, balasan, atau log. Letaknya di `~/.config/hyung-homies/telegram.env` (izin 600) dan keyring `gh`.
- Aturan yang mengatur agen tidak boleh diubah oleh agen (daftar di `alur-perubahan-kode.md`).
- Tanpa em dash. Tulis dengan gaya manusia (`postcheck.py` memeriksanya).

## Status (2026-11-20)

Selesai dan teruji: struktur 21 agen dan skill (`claude plugin validate` lulus), `postcheck.py`, `biaya.py`, `scoreboard.py`, `gerbang.py`, `telegram_bot.py` (hanya logika murni, selftest lulus), `trends.py` dan `streams.py` di data nyata, kantor virtual Claude-Office di mode simulasi (di scratchpad, bukan di repo).

Belum teruji: `moments.py --mood` (`numpy` dan `faster-whisper` belum terpasang), jalur jaringan dan tombol bot Telegram.

Selesai 2026-11-22: `scripts/opencode_agents.py` (agen ke `.opencode/agents/`, dimuat `opencode agent list` dan izin tampil benar, belum dicoba menjalankan agen, model belum diisi).

Selesai 2026-11-24: migrasi ke OpenCode V2 (v2.4.1). `AGENTS.md` sebagai berkas konteks, `opencode.json` memuat `skills: ["./skills"]` dan izin keras, konverter menulis frontmatter V2 (`permissions`) dengan model `opencode-go/deepseek-v4.1-flash` untuk semua peran. `opencode debug agents` memuat 21 agen. Belum ada agen yang dijalankan (hemat token).

Selesai 2026-11-24: tokensave MCP aktif untuk proyek ini (`opencode mcp list` menunjukkan connected). Indeks ada di `.tokensave/` (di-gitignore), tool diizinkan tanpa prompt. `tokensave sync` dijalankan 2026-11-25: 0 berkas berubah, 90 berkas, 784 node, 431 edge.

Selesai 2026-11-25: izin OpenCode V2 diperbaiki di konfigurasi global. Kunci `permission` (bentuk V1) diabaikan V2, jadi dialog izin tetap muncul; diganti entri `permissions` berisi `{ action: shell, resource: "*", effect: allow }`. `opencode debug agents` memuat 21 agen peran (29 termasuk agen bawaan). Dua commit di `auto/2026-11-24-migrasi-opencode` belum di-merge ke `main`.

Selesai 2026-11-25: `cut.py` dan `check.py` teruji ujung ke ujung tanpa jaringan (ffmpeg terpasang). Sumber sintetis 1920x1080 60 detik, transkrip tiruan, `candidates.json` tiruan: layout `blur`, `fill`, dan `react` (`--cam` manual) menghasilkan 1080x1920 30 fps, hook box, caption per kata dan `bubble`, judul box, audio -14 LUFS. `check.py` PASS pada klip tanpa kampanye dan FAIL dengan alasan benar begitu `campaigns.md` memberi batas 25 detik, hashtag, dan mention (exit 1). Catatan: font `Arial Black` tidak ada di mesin ini, libass jatuh ke Noto Sans Bold; hasilnya terbaca, tapi bukan gaya tebal Arial Black. `--layout react`/`facecam` dengan `--cam auto` (deteksi wajah) tetap belum teruji karena butuh VOD streamer asli.

Selesai 2026-11-25: `CLAUDE.md` dihapus, isinya jadi `AGENTS.md` biasa (bukan symlink) karena pemakaian penuh di OpenCode. Riset skill, repo, dan metrik retensi ditulis di `docs/catatan/RISET-SOCMED-DAN-DISTRIBUSI.md`.

Selesai 2026-11-26: kantor virtual menjadi pixel art isometrik layar penuh, digambar dari kode tanpa aset pihak ketiga. Empat ruang berdinding rendah, 21 meja, perabot, dan kamera yang menyesuaikan layar. Komisaris berjalan dengan WASD, meja dan dinding menahan langkah, dan `E` membuka panel agen. Nama 21 peran tampil di kanvas. Status nyata tetap dari `kantor-events.jsonl`; tanpa server kembali ke simulasi. `npm test` dan build lulus.

Selesai 2026-11-25: `scoreboard.py` mencatat retensi, bukan hanya views. Kolom baru: `length_sec`, `hook`, `pillar`, `skip3s`, `watch_s`, `full_pct`, diisi lewat `scoreboard.py add --length-sec/--hook/--pillar` dan `scoreboard.py retensi --skip3s/--watch-s/--full-pct`. `report` menampilkan median per platform, menolak menyimpulkan di bawah 20 posting, dan tetap membaca CSV lama 8 kolom. Selftest lulus. `skills/learning-loop/SKILL.md` ikut diperbarui.

Selesai 2026-11-27: `scripts/jadwal.py` sebagai antrean posting lokal. `tambah` menolak klip bila hak kosong/`TAHAN`, `check.py` gagal, atau `postcheck.py` gagal (selftest dan uji ujung ke ujung dengan klip sintetis lulus). `siap` menampilkan entri yang waktunya lewat dan berkasnya masih ada, `tandai` menutup status `terbit`/`gagal`. Berkas antrean `$CLIP_DESK_HOME/jadwal.jsonl`. Skrip ini tidak mengunggah apa pun karena login dan token platform tetap milik pemilik.

Belum ada: unggah otomatis ke platform (butuh token API), penjadwal pemicu bangun 24 jam, pembaca performa YouTube/Facebook, server (VPS).

## Keputusan pemilik

- Repo: `herbayulet/hyung-homies-agency`, private, login `gh` HTTPS dengan token granular satu repo.
- Mulai 25 November 2026 pemakaian pindah ke OpenCode (akun Claude bukan milik pribadi). Model dibagi per peran, usulan di `docs/catatan/RENCANA-OPENCODE-DAN-SERVER.md`. Minta pemilik menempel hasil `opencode models`.
- Server: belum dibeli. Rekomendasi Niagahoster KVM 2. Selama pengembangan jalan di laptop.
- Strategi 60 hari ada di `skills/agency/references/strategi-monetisasi.md`: kampanye klipping resmi (pasar Inggris) plus konten brand orisinal. Target $100 sampai $300 per bulan di bulan ke-2 adalah target, bukan jaminan.
- Wajah tidak wajib. Jalur kampanye jalan tanpa wajah.
- Sinyal momen Twitch (ide dari openshorts) belum diimplementasi.
- 2026-11-25: jalur otomatisasi memakai API resmi platform. App developer didaftarkan pemilik, gratis, dan untuk akun sendiri cukup Standard Access tanpa App Review. Angka retensi dicatat manual sampai token pertama siap.
- 2026-11-25: jalur Adobe adalah Adobe Stock (royalti aset), bukan plugin Creative Cloud Marketplace.
- 2026-11-25: proyek sepenuhnya di OpenCode. Satu berkas konteks `AGENTS.md`, tanpa `CLAUDE.md`.
- 2026-11-25: posting dan penjadwalan diserahkan ke agen. Gerbang wajib tetap berlaku, aturan keras lama dicabut.
- 2026-11-25: jalur otomatisasi memakai API resmi platform, bukan scraper. Bot Telegram sudah ada dan jalan.

## Menunggu pemilik

1. Atribusi `Co-Authored-By: Claude` di commit: pilihan A (biarkan) atau B (hapus dan push ulang paksa). Belum dijawab.
2. `ffmpeg` sudah terpasang (dites 2026-11-25). Sisa: izin memasang `yt-dlp` (jalur unduh), `numpy` + `faster-whisper` (uji `moments.py`), dan font tebal gaya Arial Black/Anton ke `~/.local/share/fonts` tanpa sudo.
3. Batas biaya token per hari.
4. Laporan percobaan ke Telegram. (Batas token GitHub diuji 2026-11-20: token `github_pat_`, hanya 1 repo privat terlihat, `ls-remote` jalan. Uji tulis ke repo lain sengaja tidak dilakukan.)
5. Payout dari Indonesia di Content Rewards dan Vyro, dicek pemilik di platform.
6. `skills/agency/references/aturan-agensi.md` butir 1 dan `tabel-izin.md` masih menulis larangan upload otomatis, padahal `keputusan/2026-11-25-posting-otomatis.md` sudah menyerahkannya ke agen. Berkas itu terlarang diubah agen, jadi pemilik yang perlu menyelaraskan.

## Peta repo

- `opencode.json`: konfigurasi OpenCode (skill, izin keras). `AGENTS.md`: satu-satunya berkas konteks proyek.
- `.opencode/agents/`: hasil konversi, di-gitignore, dibuat ulang `scripts/opencode_agents.py`.
- `agents/`: 21 peran (direksi, tech, operasional). Format Claude Code, perlu dikonversi untuk OpenCode.
- `skills/agency` (urutan kerja), `skills/rapat`, `skills/post-pack`, plus skill bawaan Bodila51.
- `scripts/`: skrip pipeline, `postcheck.py`, `biaya.py`, `scoreboard.py`, `gerbang.py`, `telegram_bot.py`.
- `deploy/`: `pre-push` (penjaga push), `telegram-setup.md`.
- `keputusan/`: catatan keputusan bertanggal, satu berkas per keputusan.
- `docs/catatan/`: review keamanan repo asal, evaluasi repo pembanding, rencana OpenCode dan server.

## Cara bekerja di OpenCode

- Jalankan `opencode` dari akar repo (`source/`), bukan folder induk. `AGENTS.md` dan `opencode.json` hanya terbaca dari sini.
- `AGENTS.md` satu-satunya berkas konteks proyek. `CLAUDE.md` dihapus 2026-11-25 karena pemakaian penuh di OpenCode, jangan dibuat lagi.
- Skill dibaca dari `skills/` lewat `opencode.json` (`skills: ["./skills"]`), tanpa salin. Path `${CLAUDE_PLUGIN_ROOT}` sudah diganti path relatif akar repo.
- Subagen dipanggil lewat tool `subagent`, bukan `Agent`.
- Regenerasi agen setelah mengubah `agents/*.md`: `python3 -I scripts/opencode_agents.py`. Hasilnya di `.opencode/agents/` (di-gitignore).
- Verifikasi tanpa biaya model: `opencode debug agents` dan `opencode debug config`.
- Model semua peran masih `opencode-go/deepseek-v4.1-flash` (pilihan hemat). Naikkan peran gerbang setelah batas biaya harian ditetapkan.
- Batas izin di `opencode.json` tanpa prompt berulang: shell bebas kecuali `sudo`, `git push`, `gh` yang ditolak; baca `.env`, `~/.ssh`, dan `~/.config/hyung-homies` ditolak.
- Subagen boleh mengubah kode, tapi edit `agents/*.md`, `skills/agency/references/**`, `skills/agency/SKILL.md`, `scripts/gerbang.py`, `deploy/**`, dan `.gitignore` ditolak di berkas agen hasil konversi. Hanya agen utama pemilik yang bisa mengubahnya.

## Cara bekerja

Satu perubahan per cabang `auto/<tanggal>-<slug>`. Jalankan `python3 -I scripts/gerbang.py` sebelum menyerahkan. Penulis tidak meninjau pekerjaannya sendiri (QA, keamanan, peninjau terpisah). Laporan ke pemilik lewat `scripts/telegram_bot.py kirim`.

## tokensave

Indeks kode lokal sudah aktif di `.tokensave/` (di-gitignore). Sebelum membaca berkas kode, pakai tool MCP tokensave: `tokensave_context`, `tokensave_search`, `tokensave_callers`, `tokensave_callees`, `tokensave_impact`, `tokensave_node`, `tokensave_files`, `tokensave_affected`. Hasilnya dari graf, bukan baca ulang berkas, jadi lebih hemat token.

Kalau pertanyaan struktural tidak terjawab tool, query SQLite `.tokensave/tokensave.db` (tabel `nodes`, `edges`, `files`). Setelah mengubah kode, jalankan `tokensave sync`. Semua tool tokensave diizinkan tanpa prompt lewat `opencode.json`.

## Konten sepeda (serah terima 2026-12-11)

- Footage: `jobs/sepeda-uji-1/mentah/IMG_9862.MOV` (gitignored). Hasil terbaru: `hasil/reels-5.mp4`, `story-3.mp4`, `foto-2.jpg`. Catatan edit dan copy ada di `jobs/sepeda-uji-1/agency/`.
- Render: `python3 -I scripts/edit_pov.py` (ffmpeg, tanpa model, tanpa token). Opsi ada di `skills/edit-pov-sepeda/SKILL.md`. Resep terbaik sejauh ini: tanpa ramp, zoom, grade; `--angin`; potong keras; teks gaya bersih; payoff lewat `--akhir`.
- Nilai pemilik untuk versi efek: C-. Penyebab: efek terlihat buatan AI, hook cuma label, bahasa baku, ending memakai footage yang sama dari awal. Urutan klip harus maju (kronologis).
- Bahasa sepeda: Indonesia santai (lihat `skills/hook-pov-sepeda/SKILL.md`). Jangan mengarang kejadian yang tidak ada di footage.
- Musik: jangan dibakar ke video. Suara asli footage dulu.
- HyperFrames sudah dicoba di folder sementara (render jalan, 5 detik klip sekitar 18 dtk, butuh Node dan Chrome). Belum dipasang di repo. Untuk potong dan teks statis ffmpeg cukup.
- Belum dinilai pemilik: reels-5 (gerak dan audio belum ditonton oleh agen).
- Model: semua peran `opencode-go/deepseek-v4.1-flash`. Sudah dites membaca gambar (frame) dengan benar.
