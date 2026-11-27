# Setup API resmi: langkah, token, dan siapa mengerjakan apa

Tanggal: 2026-11-25. Dipakai untuk membaca analitik akun sendiri dan (nanti) menjadwalkan posting. Semua gratis. Yang berbayar hanya server, dan itu belum perlu.

## Apa itu "token yang harus dibuat sendiri"

Bayangkan app sebagai kartu akses yang didaftarkan sekali ke platform. Token adalah kata sandi sementara yang diberikan platform kepada kartu itu, supaya skrip bisa membaca data akun kita tanpa pernah tahu kata sandi asli akun.

- Dibuat di halaman developer platform, sekali, lewat browser.
- Bentuknya teks panjang. Disimpan di `~/.config/hyung-homies/`, izin 600, di luar repo.
- Bisa dicabut kapan saja dari halaman yang sama. Kalau bocor, cabut lalu buat baru.
- Tidak sama dengan kata sandi akun. Tidak bisa dipakai untuk login biasa.

Pembagian kerja:
- **Kamu**: klik di halaman developer, verifikasi identitas, dan menekan tombol "Allow" saat akunmu diminta memberi izin. Ini butuh login dan 2FA milikmu, tidak bisa saya wakilkan.
- **Saya**: menulis skrip, menyimpan token, menarik angka, menyegarkan token yang kedaluwarsa, dan menjadwalkan posting. Semua dari terminal.

## Urutan yang disarankan

| Urutan | Platform | Perkiraan waktu | Kesulitan | Kenapa urutannya ini |
|---|---|---|---|---|
| 1 | YouTube | 30 sampai 60 menit | mudah | Google Cloud paling jelas, kuota gratis 10.000 unit per hari, retensi per detik tersedia |
| 2 | Instagram + Facebook | 45 sampai 90 menit | sedang | Butuh akun profesional dan Business portfolio. Untuk akun milik sendiri cukup Standard Access, tanpa App Review |
| 3 | TikTok | 1 sampai 4 minggu | sulit | Sejak 20 Maret 2026 wajib mengisi Accounts API Access Application Form, lalu review |

Penting: App Review hanya wajib kalau aplikasi membaca akun milik orang lain. Untuk akun kita sendiri, Standard Access sudah cukup. Jadi tidak ada review berbulan-bulan untuk jalur ini.

## Langkah 1: YouTube

1. Buka `console.cloud.google.com`, buat project baru, misal `hyung-homies`.
2. Menu APIs and Services, aktifkan **YouTube Analytics API** dan **YouTube Data API v3**.
3. OAuth consent screen: pilih External, isi nama app, tambahkan emailmu sebagai test user. App tetap berstatus Testing, dan itu cukup untuk akun sendiri.
4. Credentials, buat **OAuth client ID**, tipe Desktop app. Simpan client id dan client secret ke berkas, jangan ke repo.
5. Saya jalankan skrip kecil sekali untuk membuka halaman izin. Kamu login dan tekan Allow. Hasilnya refresh token.
6. Simpan ke `~/.config/hyung-homies/youtube.env`, izin 600.

Token YouTube tidak kedaluwarsa selama tidak dicabut. Kalau app testing tidak dipakai 6 bulan, Google bisa membekukannya, tinggal ulangi langkah 5.

## Langkah 2: Instagram dan Facebook

1. Pastikan akun Instagram sudah akun profesional (Creator atau Business) dan tertaut ke satu Facebook Page.
2. Buka `developers.facebook.com`, buat app tipe Business.
3. Tambahkan produk Instagram, hubungkan akun Instagram dan Page-nya.
4. Di Graph API Explorer, minta izin: `instagram_basic`, `instagram_manage_insights`, `pages_read_engagement`, `pages_show_list`. Untuk posting nanti: `instagram_content_publish`.
5. Tukar token pendek menjadi long-lived token 60 hari, lalu simpan ke `~/.config/hyung-homies/meta.env`, izin 600.
6. Token 60 hari perlu disegarkan sebelum habis. Saya bisa menjadwalkan pengingat, tapi penyegaran tetap butuh satu klik darimu.

Catatan: nama metrik berubah dari waktu ke waktu. Yang kita pakai sekarang `reels_skip_rate` dan `ig_reels_avg_watch_time`. Kalau dashboard berubah, cek changelog Meta, jangan mengarang.

## Langkah 3: TikTok (ditunda)

TikTok butuh: app di `developers.tiktok.com`, scope `video.list` dan `video.insights`, formulir Accounts API, lalu review. Sampai itu selesai, angka TikTok dicatat manual. Jangan tunda pekerjaan lain karena ini.

## Setelah token ada, yang saya kerjakan

1. `scripts/analytics.py`: tarik views, retensi, dan durasi per posting, lalu isi `scoreboard.csv` lewat fungsi yang sudah ada.
2. `scripts/jadwal.py`: antrean draf dan jadwal, dengan penahan: klip harus lolos `check.py` dan `postcheck.py` sebelum masuk antrean. Bagian antrean lokal sudah ada (2026-11-27). Yang belum: unggahnya sendiri, karena butuh token.
3. Laporan harian dan mingguan otomatis lewat `scripts/telegram_bot.py kirim`.
4. Penjadwalan lokal dengan cron selama masih di laptop. Server baru perlu kalau laptop tidak bisa menyala terus.

## Telegram

Tidak perlu menunggu API. Yang dibutuhkan hanya dua baris dari BotFather:

1. Chat `@BotFather`, kirim `/newbot`, ikuti dua pertanyaan, salin token.
2. Kirim satu pesan ke bot barumu, lalu ambil id pemilik (owner id) lewat `getUpdates`. Ini yang dipakai, bukan id grup.
3. Simpan ke `~/.config/hyung-homies/telegram.env`, izin 600, isi `TELEGRAM_BOT_TOKEN=...` dan `TELEGRAM_OWNER_ID=...`.

Setelah itu laporan bisa dikirim dari sini dengan `python3 -I scripts/telegram_bot.py kirim --jenis status --judul "..."`. Bot tidak bisa membaca pesan orang lain dan tidak bisa memposting ke sosmed.

## Server: jangan beli dulu

- Selama pengembangan: laptop menyala saat kerja, cron lokal cukup. Biaya nol.
- Kalau nanti butuh 24 jam: DigitalOcean droplet 1 vCPU 1 GB sekitar 6 dolar per bulan, cukup untuk cron dan skrip Python. Niagahoster KVM 2 (sekitar Rp116.000) lebih besar daripada yang dibutuhkan sekarang.
- Postiz self-host butuh 2 vCPU dan 2 GB, jadi baru relevan kalau benar-benar mau menjadwalkan lintas platform tanpa app sendiri.
- Urutannya: token dulu, skrip jalan di laptop, ukur pemakaian nyata, baru sewa server. Membeli server sebelum ada yang dijalankan hanya membakar uang.

## Yang tidak dilakukan

- Tidak ada scraper atau otomatisasi login. Itu melanggar ToS dan memicu pembatasan akun.
- Token tidak pernah masuk repo, tidak pernah ditempel di obrolan, tidak pernah masuk log. `gerbang.py` memeriksa pola token sebelum commit.
- Posting otomatis belum diaktifkan. Aturan keras repo masih melarangnya sampai pemilik mengubahnya.
