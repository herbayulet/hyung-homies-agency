# Strategi 60 hari: personal branding dan kampanye klipping

Tanggal: 2026-11-20. Angka berasal dari hasil pencarian hari ini (blog pihak ketiga dan situs kampanye, sebagian dari mereka berjualan alat klipping). Cek ulang di platform sebelum bertindak. Semua yang tidak terkonfirmasi diberi label.

## Tujuan dan batas jujur

Tujuan pemilik: dikenal luas di banyak negara, hasil produksi yang menarik semua kalangan, penghasilan tambahan ratusan dolar setelah 1 sampai 2 bulan.

Agensi bisa menjanjikan sistem, disiplin, dan pengukuran. Agensi tidak bisa menjanjikan angka. Ratusan dolar mungkin tercapai, tidak dijamin. Sumber-sumber riset sendiri menulis bahwa bulan pertama pemula biasanya beberapa dolar sampai beberapa ratus, dan klaim "$5.000 di bulan pertama" adalah tanda bahaya.

## Fakta uang (dari riset)

- Median kampanye Content Rewards: $1 per 1.000 views. Separuh kampanye antara $1 dan $2, hanya 12% membayar $3 atau lebih. Platform memotong 10%.
- Gaming: median sekitar $1,13 per 1.000 views (16 November).
- GTA 6, 19 November: 13 kampanye terbuka. Sembilan per-view ($0,35 sampai $2,00, lima di antaranya $1,00, batas $35 sampai $400 per klip), empat berupa pool yang dibagi. Klip 10.000 views membayar $0 sampai $13,50 setelah fee.
- Pool streamer Lacy ($25.000) sudah mencapai 258 juta views dari 4.545 kreator. Persaingannya ramai.
- Yang membuat klip tidak dibayar: di bawah minimum per klip (sering sekitar $2, yaitu 2.000 views di $1), Vyro menahan sampai 5.000 views, melewati batas klip, klip melanggar brief, anggaran habis (65 dari 99 kampanye contoh sudah memakai setengah anggaran), 5 sampai 10 persen views ditolak saat verifikasi, pembayaran tertahan sekitar 72 jam.
- Median kampanye punya sekitar 40 klipper yang bersaing.
- Vyro (milik Viewstats): sekitar $1 sampai $3 per 1.000 views, dana ditahan sampai kampanye selesai, tarik minimal $10 lewat Stripe atau PayPal.
- **Payout dari Indonesia: tidak terkonfirmasi di sumber mana pun.** Cek halaman bantuan platform sebelum membuang waktu.
- Platform tidak membayar klip orang lain (lihat `aturan-agensi.md`), jadi uang dari klip datang dari kampanye, bukan dari TikTok, Facebook, atau YouTube.

## Hitungan target

Di $1 per 1.000 views dan fee 10%, penghasilan bersih $0,90 per 1.000 views yang disetujui.

| Target per bulan | Views disetujui | Per hari | Per posting (9 posting per hari) |
|---|---|---|---|
| $100 | 111.000 | 3.700 | 410 |
| $300 | 333.000 | 11.100 | 1.235 |

Pemula sering mendapat ratusan views per klip. Satu sumber menyebut median bisa naik ke sekitar 3.000 dengan kemampuan hook. Karena itu: bulan 1 dianggap $0 sampai puluhan dolar. Target $100 sampai $300 realistis untuk bulan 2, dan hanya kalau klip lolos verifikasi dan melewati minimum.

## Dua mesin berjalan bersamaan

- **Mesin A, kampanye:** uang tercepat. Tidak butuh pengikut, tapi kecil, ramai, dan penuh syarat.
- **Mesin B, personal branding:** lambat. Hanya ini yang bisa dimonetisasi platform dan yang menarik kerja sama dan kampanye yang lebih baik.

Mesin A tidak menunggu mesin B. Mulai minggu 1.

## Brand

Konten klip kampanye bertujuan dibayar kampanye. Konten brand harus orisinal supaya tidak ditolak aturan platform:
- Meta (13 Maret 2026): bereaksi, menarasikan layar tanpa tambahan bermakna, dan mengunggah ulang dengan batas, caption, atau ubah kecepatan dianggap tidak orisinal.
- YouTube: konten yang dipakai ulang dari kanal atau platform lain tanpa perubahan berarti tidak layak monetisasi.
- TikTok Creator Rewards: hanya video orisinal di atas 1 menit.

Lajur konten brand (milik kita, orisinal):
1. "Membangun agensi klip AI dengan terbuka": layar kantor virtual, notulen rapat, hasil `postcheck`, kegagalan dan perbaikannya. Jarang ada, dan semua materinya milik sendiri.
2. Analisis momen: kenapa klip ini ramai, dengan data dari `scoreboard.py` kita sendiri.
3. Panduan dan tips GTA 6 hasil riset sendiri. Setiap fakta butuh sumber resmi (aturan keras).
4. Untuk TikTok, satu seri berdurasi di atas 1 menit supaya layak program imbalan.

Keputusan pemilik (belum diputuskan, tidak saya tebak): nama akun, tampil wajah atau tanpa wajah, bahasa suara. Satu nama yang sama di semua platform. Bio menjelaskan isi akun tanpa klaim penghasilan.

## Jadwal

**Hari 1 sampai 3 (persiapan)**
- Pemilik memasang `ffmpeg`. `pipeline-engineer` menguji alur pada satu video yang haknya jelas.
- `creator-relations` memeriksa apakah payout bisa ke akun pemilik di Content Rewards dan Vyro. Kalau tidak bisa, seluruh Mesin A ditinjau ulang sebelum waktu terbuang.
- Pemilik membuat akun (agen tidak membuat atau memegang akun). Membaca syarat layanan dan aturan pajak penerima pembayaran.
- `creator-relations` menyerahkan shortlist 3 sampai 5 kampanye (lihat skor di bawah).

**Minggu 1 sampai 2**
- 2 sampai 3 klip per hari dari kampanye yang diikuti, mengikuti brief persis (footage, platform, caption, pengungkapan).
- 1 konten orisinal per hari untuk brand.
- Catat setiap posting di `scoreboard.py`.

**Minggu 3 sampai 4**
- Mencapai 20 posting. `data-analyst` menilai rubrik skor untuk pertama kali. `cmo` mengganti lajur yang sepi.
- Pembaca performa YouTube dipasang bila sudah ada akun dan data.

**Minggu 5 sampai 8**
- Naikkan ke 4 sampai 6 klip per hari hanya kalau dua minggu terakhir klip yang lolos review minimal 80% dan biaya masih di bawah batas.
- Daftar Vyro. Tambah kampanye luar negeri non-GTA ketika GTA sepi.
- Hari ke-60: tinjauan. Pendapatan berstatus `paid` (bukan perkiraan), biaya nyata, keputusan lanjut, ubah arah, atau berhenti. `ceo` menulis keputusannya di `keputusan/`.

## Memilih kampanye (creator-relations)

Beri skor tiap kampanye. Jangan ikut kalau gagal di salah satu gerbang.

| Gerbang | Tolak kalau |
|---|---|
| Audiens | bukan pasar berbahasa Inggris (kampanye Indonesia hanya pengisi, bukan inti) |
| Anggaran | sisa di bawah 30% |
| Batas dan minimum | tidak ada batas jelas, atau minimum membuat klip kecil tidak dibayar |
| Aturan | footage atau pengungkapan yang tidak bisa dipenuhi |
| Pembayaran | metode tidak tersedia untuk akun pemilik, atau dana ditahan lama tanpa kejelasan |
| Biaya masuk | meminta bayaran untuk "akses kampanye" (hampir pasti penipuan) |

Yang lolos diperingkat dari: tarif, batas per klip, sisa anggaran, jumlah klipper, kecepatan bayar.

Pintu masuk yang disebut hasil riset (belum diverifikasi, dan beberapa situs itu sendiri berjualan): Content Rewards (Whop), Vyro, serta halaman daftar kampanye GTA 6 seperti gta6clippers.com, gtaviclipper.com, dan openclip.app. Verifikasi kampanye langsung di platform kampanyenya, bukan lewat situs perantara.

## Riset 30 hari (bahan produksi)

Saya menafsirkan "riset 30 hari" sebagai riset tren 30 hari terakhir untuk menentukan bahan produksi. Kalau maksudmu hal lain, bilang.

`brand-strategist` memperbarui `riset-30-hari.md` seminggu sekali:
- topik dan momen yang naik, dan kreator berbahasa Inggris yang besar (dari `trends.py` dan `streams.py`)
- format yang menang dan yang jenuh
- celah yang belum diisi halaman lain
- satu sampai dua game atau topik cadangan

Setiap temuan ditulis dengan tautan sumbernya. Perbedaan fakta dan dugaan diberi label `DUGAAN`.

## Kalau GTA sepi

Pemicu: rata-rata views per klip GTA turun lebih dari 40% selama 7 hari, atau kampanye GTA yang diikuti habis anggaran. Tindakan: `cmo` mengusulkan satu game atau streamer lain dari `riset-30-hari.md`, `creator-relations` mencari kampanye Gaming (median sekitar $1,13), `ceo` memutuskan. GTA tetap inti di awal.

## Hemat token

- Pencarian tren dijalankan skrip terjadwal, bukan agen. Agen dibangunkan hanya kalau ada stream atau video melewati ambang penonton.
- `biaya.py check` dijalankan sebelum agensi dibangunkan. Batas tercapai, agensi tidur.
- Rapat pagi hanya `cfo`, `cmo`, `cto`, lalu `ceo`. Tidak ada putaran debat kedua.
- Agen membaca ringkasan (`status.md`, laporan graf dari graphify), bukan seluruh berkas job. Transkrip disimpan per video dan tidak diproses ulang.
- Model murah untuk peran rutin, model kuat hanya untuk keputusan (lihat `RENCANA-OPENCODE-DAN-SERVER.md`).
- Balasan agen maksimal 10 baris. Detail masuk berkas.

## Keputusan yang masih menunggu pemilik

1. Nama akun, wajah atau tanpa wajah, bahasa suara.
2. Hasil cek payout Indonesia di Content Rewards dan Vyro.
3. Kampanye mana yang diikuti, setelah `creator-relations` menyerahkan shortlist.
4. Batas biaya token per hari.
5. Persetujuan memasang `ffmpeg`.
