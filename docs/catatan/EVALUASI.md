# Evaluasi agensi GTA VI terhadap repo pembanding

Tanggal: 2026-11-20. Metode: clone dangkal ke scratchpad, baca README, struktur, dan modul kunci. Tidak ada kode dijalankan. Zip tidak dibuka.

## Repo yang dibaca

| Repo | Commit | Lisensi | Boleh dipakai |
|---|---|---|---|
| iamgiolaga/ceo-of-agents | cb97e0b | MIT | Ide dan pola boleh ditiru, kode boleh dipakai dengan atribusi |
| mutonby/openshorts | b3cd947 | MIT | Sama. Catatan: bagian cloud-nya milik perusahaan (TONVI TECH SL), pakai versi self-host saja |
| asv-digital/agents-agencia-marketing | 8baa73b | Tidak ada LICENSE | Tanpa lisensi, hak cipta tetap pada pemilik. Hanya baca daftar judul, jangan salin isi. Ide umum (peran agensi) bebas |

## Temuan per repo

### ceo-of-agents (struktur kantor dan persetujuan)
- Tiga tingkat persetujuan: `free` (kerjakan dan sebut), `notice` (satu baris sebelum bertindak), `ok` (butuh izin CEO). `publish`, `spend-money`, `contact-people`, `deploy` selalu `ok`.
- Ada repo markas (hq) yang mencatat setiap keputusan, dan skill `record-decision`, `weekly-brief`, `intake`.
- Agensi kita baru punya satu aturan: "tidak ada upload otomatis". Belum ada tabel tingkat izin yang eksplisit.

### openshorts (pemotong klip)
- Pemilihan momen memakai LLM (Gemini) dengan harga per model dan batas belanja (`test_spend_limits.py`). Kita memakai kata kunci.
- `twitch_signals.py` membaca klip yang dibuat penonton Twitch di VOD yang sama sebagai sinyal momen. Sinyal ini menangkap momen gaming yang sunyi (kejar-kejaran, tabrakan) yang transkrip beri skor rendah. Hanya butuh Twitch client id dan secret, tanpa akun.
- Dua orang di layar ditumpuk, caption di sambungan, dan pelacakan wajah.
- Posting ke TikTok, YouTube, Facebook lewat layanan pihak ketiga Upload-Post (akun sendiri).
- Ada folder `docs/compliance` (retensi data, subprocessor) dan tes untuk isolasi tenant. Berlebihan untuk kita, tidak perlu ditiru.

### agents-agencia-marketing
- 57 judul peran dan prosedur agensi (brief, QBR, SLA, rentabilitas, churn, upsell). Hanya daftar judul yang saya baca.
- Untuk kita relevan: ritme laporan mingguan, ata rapat dengan action items, matriks eskalasi, alur persetujuan 3 putaran. Sebagian besar untuk agensi dengan klien berbayar, kita tidak punya klien.

## Bolong agensi kita (berurutan menurut dampak)

1. Belum ada yang diuji di video asli (`ffmpeg` belum terpasang). Prioritas satu.
2. Sinyal momen hanya transkrip dan volume. Tambah sinyal klip penonton Twitch (ide dari openshorts), dengan kode ditulis sendiri.
3. Tidak ada tabel tingkat izin (`free`, `notice`, `ok`) seperti ceo-of-agents. Aturan agensi perlu satu tabel supaya tiap agen tahu batasnya.
4. Tidak ada catatan keputusan yang bisa dilacak. Tambah `keputusan/` bertanggal, bukan hanya `notulen.md` yang tertimpa.
5. `biaya.csv` dan pencatatan token belum ada penulisnya. CFO membaca berkas kosong.
6. Tidak ada pengumpul angka views. Tanpa ini `data-analyst` tidak punya bahan (lihat bagian dasbor di bawah).
7. Agen tech belum ada (`devops-engineer`, `pipeline-engineer`). Ditulis di langkah ini.
8. Kata kunci mood hanya bahasa Inggris dan tidak mendengar tawa.
9. Tidak ada CI, tes skrip selain `postcheck.py`, dan versi dependensi belum dikunci.
10. Pemicu bangun 24 jam belum dibuat.

## Menghubungkan dasbor Facebook, TikTok, YouTube

Catatan: bagian ini dari pengetahuan umum saya, bukan dari repo yang dibaca, dan aturan API berubah. Cek dokumentasi resmi sebelum membangun.

Tiga jalur, dari termudah:
1. **Manual dulu (disarankan untuk minggu pertama).** Kamu menyalin views 12, 24, 72 jam ke `scoreboard.csv`. Di bawah 20 posting, sampel terlalu kecil untuk apa pun, jadi otomatisasi belum menghemat banyak.
2. **API resmi.** YouTube Analytics API paling mudah (OAuth Google, ada kuota gratis). Facebook Page Insights lewat Graph API butuh akun Page dan aplikasi pengembang. TikTok butuh aplikasi pengembang yang disetujui TikTok, dan akun baru sulit lolos. Semuanya butuh token yang kamu buat sendiri dan simpan di server, bukan di repo.
3. **Layanan pihak ketiga (Upload-Post dan sejenisnya).** Satu koneksi untuk ketiganya, tapi berbayar di paket tertentu dan kamu menyerahkan akses akun ke pihak ketiga. Putuskan sendiri, saya tidak memasangnya.

Aturan untuk semua jalur: token disimpan di server (di luar repo), hanya izin baca (read-only analytics) yang diminta, dan agen tidak punya izin posting.

## Untuk dibagikan di FB pribadi, TikTok baru, YouTube Shorts baru

- Bagikan prosesnya: layar kantor virtual, notulen rapat, hasil `postcheck`. Itu milikmu.
- Jangan tulis angka penghasilan atau "agensi ini menghasilkan uang". Belum ada datanya.
- Klip dari stream orang lain tanpa kampanye atau izin: tahan. Akun baru paling mudah kena batasan.
- Sebelum repo dipublikasikan: pindai email, nama, token. Beri atribusi ke Bodila51 (MIT), W17ant (MIT, kantor), dan sebutkan bahwa skin Dunder Mifflin tidak dibawa.

## Rencana perbaikan

1. Tulis `devops-engineer` dan `pipeline-engineer`.
2. Tambah tabel izin ke `aturan-agensi.md`.
3. Tambah `scripts/biaya.py` dan `scripts/scoreboard.py` kecil (catat biaya, impor CSV views).
4. Pasang `ffmpeg`, uji alur penuh pada satu video.
5. Tambah sinyal klip Twitch ke `moments.py` (tulis sendiri).
6. Setelah 1 sampai 5 stabil: penjadwal pemicu bangun.
