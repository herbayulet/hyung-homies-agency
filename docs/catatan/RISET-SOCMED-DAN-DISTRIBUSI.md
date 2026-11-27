# Riset: skill, repo, dan data untuk kerja setara agensi sosial media

Tanggal: 2026-11-25. Metode: pencarian web dan baca README repo, belum ada yang dipasang atau dicoba. Angka dari pihak ketiga ditandai. Harga dan syarat platform berubah cepat, cek halaman resmi sebelum memutuskan.

## Kesimpulan singkat

Tidak ada repo atau skill yang membuat klip FYP. Yang tersedia dibagi tiga, dan hanya yang ketiga yang benar-benar baru untuk kita:

1. **Alat distribusi** (jadwal, posting, analitik): sudah matang, layak dipakai nanti.
2. **Alat prediksi viral**: hampir semuanya mainan atau non-komersial. Jangan jadi fondasi.
3. **Metrik retensi resmi per platform** (skip rate, watch time, retention curve): ini yang menjawab pertanyaan soal hook, durasi, dan topik. Semuanya lewat API resmi, gratis, tapi butuh app review berminggu-minggu.

Agen tidak bisa memaksa distribusi. Yang bisa dikendalikan: 3 detik pertama, panjang klip, pilihan topik, dan kecepatan iterasi setelah data masuk.

## 1. Skill untuk agen (MIT, bisa disalin sebagian)

| Repo | Isi | Bintang | Catatan |
|---|---|---|---|
| `social-media-skills/skills` | 106 skill: strategi, hook, script Reels/TikTok, publishing, analitik, playbook per platform | 388 | Paling dekat dengan kerja agensi. MIT. Deskripsi per skill ikut masuk context, jadi jangan pasang 106 sekaligus |
| `DoddleHQ/doddle-social-media-skills` | 30 skill + toolkit `dsocial` (stdlib Python) untuk validasi caption, hashtag, kalender, audit | baru | Menarik karena angkanya dihitung skrip, bukan dikarang model. MIT |
| `kaimai-apex/digital-marketing-agency-claude-md-skills` | 86 skill marketing hasil ringkas 913 skill | - | Satu berkas per skill, tanpa build step. Lisensi perlu dicek per berkas |
| `superamped/ai-marketing-skills` | 18 skill riset pasar, audit SEO, analitik kampanye | - | Ringan, cocok untuk uji format |

Aturan pasang: ambil 3 sampai 5 skill yang menyentuh pekerjaan kita (`hook-writer`, `short-form-video-script`, `tiktok-script`, `instagram-reels`, `social-analytics`). Setiap skill menambah teks tetap di prompt, dan itu biaya token di setiap turn.

## 2. Repo distribusi dan analitik

| Repo | Lisensi | Fungsi | Catatan penting |
|---|---|---|---|
| `gitroomhq/postiz-app` | AGPL-3.0 | Jadwal dan posting 30+ kanal, analitik, API, MCP, kliping AI | Paling matang (42k bintang). Self-host butuh Postgres, Redis, Temporal, minimal 2 vCPU 2 GB. Semua app developer (Meta, YouTube, TikTok) harus kita daftarkan sendiri, approval bisa berminggu-minggu |
| `inovector/mixpost` (Lite) | MIT | Jadwal untuk Facebook Pages, X, Mastodon | Lite sengaja dibatasi; kanal lain di versi berbayar. Tidak cocok kalau target utama TikTok dan IG |
| n8n | fair-code | Otomasi antar API | Bukan khusus sosmed, tapi jalur termurah untuk merangkai skrip kita sendiri |

Catatan lisensi: AGPL berarti kalau kita menawarkan versi modifikasi sebagai layanan jaringan, sumbernya harus dibuka. Untuk pemakaian internal agensi ini tidak masalah.

## 3. Repo prediksi viral: jangan dijadikan fondasi

- `123angmish/ai-virality-predictor` (MIT, 14 bintang): skor virality dari analisis video. Kecil, belum teruji di luar repo sendiri.
- `Crow-developers/ViraSense`, `Legend2006H/ViralScope`, `MrSJx/Audience`: prediksi dari thumbnail, judul, atau persona sintetis. Semua tanpa bukti bahwa skornya berkorelasi dengan distribusi nyata.
- Meta TRIBE v2 dan `macewan/tribeV2_ViralAnalyser`: model riset respons otak, lisensi **CC BY-NC 4.0**, non-komersial. Tidak boleh dipakai agensi yang mencari uang.
- `mergedmediateam/virality-analyzer`: skill Claude, tapi bergantung layanan pihak ketiga (Higgsfield MCP).

Alasannya sederhana: label "viral" tidak punya definisi stabil, dan platform tidak membuka datanya. Model yang dilatih dari data publik akan meniru bias data itu.

## 4. Metrik resmi yang menjawab skip rate, retensi, durasi

Ini bagian yang paling berguna, dan semuanya hanya untuk akun sendiri.

| Platform | Metrik kunci | Sumber |
|---|---|---|
| Instagram (Reels) | `reels_skip_rate` (persen view yang skip dalam 3 detik pertama, ada sejak Des 2025), `ig_reels_avg_watch_time`, `views`, `reach`, `saved`, `shares` | IG Media Insights, Graph API v26 |
| TikTok | `full_video_watched_rate`, `video_view_retention` (persen penonton yang masih menonton per detik), `average_time_watched`, `total_time_watched` | TikTok Business API, scope `video.insights` |
| YouTube | `audienceWatchRatio` (kurva retensi per potongan video), `relativeRetentionPerformance` (dibanding video lain sepanjang serupa), `averageViewDuration`, `averageViewPercentage` | YouTube Analytics API |
| Facebook (Page atau profil Pro) | qualified views, watch time, earnings per post | Creator/Professional Dashboard; API terbatas |

Batasan yang perlu diketahui sekarang, bukan nanti:
- Data telat 24 sampai 48 jam. Jangan menyimpulkan apa pun di hari pertama.
- Metrik akun kecil sering kosong: IG butuh 100 pengikut untuk sebagian metrik, cerita dengan penonton di bawah 5 mengembalikan error.
- Instagram: carousel tidak punya insights, cerita hangus dalam 24 jam.
- Business Discovery (melihat akun lain) tidak memberi skip rate. Jadi data kompetitor hanya views dan like, bukan retensi.
- TikTok: akses Accounts API sejak 20 Maret 2026 wajib mengisi formulir permohonan terpisah. Ini yang paling lambat dari ketiganya.

## 5. Adobe: yang benar-benar menghasilkan uang

"Banyak yang download" bukan pendapatan. Yang ada:

1. **Creative Cloud Marketplace (UXP/CEP)**: distribusi resmi lewat aplikasi Creative Cloud. Pembayaran lewat FastSpring, potongan flat 10%, jadi pengembang dapat 90%. Butuh review tim Extensibility. Listing Insights hanya menunjukkan jumlah akuisisi per bulan, bukan uang per unduhan. Plugin gratis dipakai sebagai corong, plugin berbayar sebagai pendapatan.
2. **Adobe Stock**: jual aset, royalti per lisensi. Cocok kalau agensi menghasilkan template atau aset, bukan untuk klip GTA.
3. **Adobe Express add-on**: jalur termuda, aturan monetisasinya berbeda dan lebih longgar daripada plugin desktop.

Yang tidak ada: program bayaran per unduhan plugin. Jadi kalau tujuannya uang dari Adobe, bentuk produknya plugin berbayar atau aset Stock, bukan plugin gratis yang viral.

## 6. Facebook Pro: syaratnya lebih ketat daripada yang tersiar

- In-stream ads, Ads on Reels, dan Performance Bonus **berhenti 31 Agustus 2025**. Penggantinya Facebook Content Monetization, **undangan saja**, tanpa ambang pengikut resmi.
- Pembayaran dari "qualified views": view di bawah 5 detik dan video di bawah 10 detik tidak dihitung, watch time dan negara penonton berpengaruh.
- Creator Fast Track (bayaran 1.000 sampai 3.000 dolar per bulan) hanya untuk pembuat di **Amerika, Kanada, Inggris, Australia** dengan 20.000 pengikut di platform lain. Indonesia tidak termasuk.
- Artinya: untuk akun baru dari Indonesia, Facebook bukan jalur pendapatan jangka pendek. Simpan sebagai kanal distribusi, bukan sumber cuan tahap awal.

## 7. Angka pembanding (pihak ketiga, bukan janji)

- Instagram: retensi median detik ke-3 sekitar 54% untuk Reels yang lolos uji distribusi, 28% untuk yang gagal (1.000 Reels, benchmark Maret 2026). Selisih terbesar terjadi di 1,5 detik pertama, bukan di detik ke-3.
- TikTok: 24% view berhenti sebelum 20% durasi video (9,2 juta view, studi CHI 2024). Setengah view selesai sampai habis.
- Umpan acak (Kuaishou, 2022): median play hanya 2,1 detik; 37% bertahan sampai 3 detik. Ini kondisi terdekat dengan "orang asing bertemu video kita".
- Target kerja yang masuk akal: skip rate 3 detik di bawah 30% (target internal, Instagram tidak menerbitkan angka resmi), bukan angka yang dikutip sebagai fakta.
- Durasi: TikTok 15 sampai 30 detik punya engagement tertinggi (6,00%) tetapi 120 sampai 180 detik punya median views tertinggi (11.136); Reels titik seimbangnya 45 sampai 60 detik (Socialinsider 2026, 6 juta video). Untuk klip GTA VI, mulai 20 sampai 40 detik.
- Semua angka di atas dari pihak ketiga. Yang menentukan tetap median akun kita sendiri per format, bukan tabel siapa pun.

## 8. Urutan kerja yang diusulkan

1. **Sekarang, tanpa biaya**: perluas `scoreboard.csv` dan `data-analyst` supaya mencatat skip rate, watch time, completion. Manual dulu, 3 angka per posting.
2. **Minggu ini**: pasang 3 skill terpilih dari `social-media-skills` (hook, script, analitik), bukan 106.
3. **Setelah 20 posting**: hitung median per format, baru tentukan durasi dan gaya hook. Aturan repo sudah melarang menyimpulkan di bawah 20 posting.
4. **Setelah data cukup**: daftar app developer YouTube (paling mudah), lalu Meta, lalu TikTok. Baru setelah itu Postiz self-host masuk akal, dan sekalian jadi alasan membeli VPS.
5. **Jalur Adobe**: hanya kalau ada produk plugin atau aset yang memang laku. Bukan prioritas sebelum ada pendapatan dari klip.

## 9. Yang harus dihindari

- Scraper dan bot pengikut: melanggar ToS, akun baru paling cepat kena batasan.
- Klaim "dijamin FYP" dari repo mana pun, termasuk yang berbayar.
- Memakai model non-komersial (TRIBE v2) di alur yang menghasilkan uang.
- Memasang kumpulan 106 skill sekaligus. Itu menambah puluhan ribu token di setiap turn dan memperlambat sesi, bukan mempercepat kerja.
- Memprediksi retensi dari judul atau thumbnail saja. Platform memberi kurva retensi nyata per detik, pakai itu.

## Sumber utama

- Meta IG changelog `reels_skip_rate` dan dokumentasi IG Media Insights (developers.facebook.com).
- TikTok Business API, `business/video/list` (business-api.tiktok.com).
- YouTube Analytics API, metrik retensi (developers.google.com).
- Meta Business Help Center: Facebook Content Monetization, Creator Fast Track.
- Adobe: Developer Distribution FAQ dan Creative Cloud Marketplace (developer.adobe.com), potongan 10% lewat FastSpring.
- Repo: Postiz, Mixpost, social-media-skills, Doddle, n8n.
- Benchmark pihak ketiga: Socialinsider 2026 (6 juta video), studi CHI 2024 (9,2 juta view TikTok), benchmark 1.000 Reels Maret 2026, analisis umpan Kuaishou 2022.
