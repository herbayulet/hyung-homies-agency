# Keputusan: jalur produksi drama AI Rosa's House

Tanggal: 1 Desember 2026. Pemilik: komisaris. Dijalankan: CEO.

## Keputusan

Drama dibuat **sepenuhnya dengan AI, tanpa talent, tanpa biaya**. Format harus lolos aturan monetisasi Facebook, jadi tidak boleh slideshow gambar.

Ceruk: **rumah dan warisan**, dari sudut pandang perempuan 34 tahun yang pulang ke rumah keluarga tanpa uang. Bahasa Inggris, satu lokasi utama.

Fast Track dicoret karena pemilik tidak punya 20.000 pengikut di Instagram, TikTok, atau YouTube (TikTok belasan, Instagram 605, tanpa YouTube). Jalur yang dipakai adalah jalur biasa: unggah Reels dari awal, kejar views, dan masuk gelombang undangan tanpa jaminan. Rinciannya di `docs/catatan/RISET-DIFERENSIASI-DRAMA-AI.md`.

## Kenapa bukan panel bergerak

Meta Content Monetization Policies menolak `slideshows of images` ("content that primarily displays static images played in succession") dan `static videos` ("one static image and little to no motion"). Rencana awal di `docs/catatan/RENCANA-DRAMA-AI-FACEBOOK.md` memakai 8 sampai 10 gambar AI dengan zoom lambat, dan itu persis format yang tidak bisa dibayar. Keputusan ini menggantikannya.

## Alat, semuanya gratis

| Bagian | Alat | Biaya | Catatan |
|---|---|---|---|
| Gambar karakter | Google AI Studio (Gemini image) | 0 | wajah acuan disimpan sekali, dipakai ulang |
| Gerak per shot | Google Flow, Veo 3.1 Lite | 0 | 50 kredit/hari, 10 kredit per klip 4 sampai 8 detik 720p |
| Suara | `edge-tts` | 0 | satu suara tetap per karakter |
| Potong, caption, gabung | `cut.py`, `ffmpeg` | 0 | sudah teruji |
| Unggah | manual dulu | 0 | API Facebook belum ada |

Layanan gratis yang **ditolak** karena lisensinya: Kling (free = personal use, watermark), PixVerse (free = nonkomersial), Hailuo (kredit percobaan 3 hari, watermark), Pika (0 kredit), Runway (125 kredit sekali, tidak diperpanjang).

## Konsekuensi yang harus diterima

1. **Satu episode dua hari**, bukan sehari. 5 klip per hari, satu episode 11 sampai 12 shot.
2. **Manual.** Flow gratis tidak punya API, jadi tiap shot diklik dan diunduh sendiri.
3. **Kualitas 720p, model Lite.** Cukup untuk Reels, bukan untuk tayang besar.
4. **Tidak ada jaminan undangan monetisasi.** Programnya undangan, tanpa ambang angka resmi. Format sah hanya membuat kita tidak otomatis gugur.
5. **Klaim kuota berasal dari blog pembanding.** Angka kredit dan harga Indonesia dicek ulang 1 Desember 2026 di `keputusan/2026-12-01-biaya-flow.md`, tapi tetap dari halaman bantuan dan halaman paket, bukan API. Bisa berubah kapan saja.

## Aturan produksi yang mengikat

- Setiap shot 4 sampai 5 detik dan wajib ada gerak nyata. Tidak ada gambar diam ditahan.
- Caption kecil di bagian bawah, tidak menutupi sebagian besar bingkai (itu `text montage`).
- Penandaan konten sintetis dinyalakan di setiap unggahan, karena video realistis wajib ditandai. Tidak di nama halaman, cukup di pengaturan dan deskripsi.
- Satu bahasa Inggris per unggahan.
- Reels minimum 10 detik, target 45 sampai 60 detik.
- Episode 4 di musim pertama (Rosa pingsan) diganti, karena penggambaran cedera dan kondisi medis termasuk kategori yang monetisasinya dikurangi.

## Urutan kerja

1. Tujuh episode uji, bukan 60.
2. Setiap episode dicatat di `scoreboard.csv`: panjang, hook, pillar, retensi 3 detik.
3. Keputusan lanjut atau berhenti setelah tujuh episode, bukan setelah satu episode terasa bagus.

## Yang masih menggantung

- Bio, kategori, dan nama halaman belum disesuaikan karena halaman pembanding di Facebook tidak bisa dibuka tanpa login.
- Undangan Content Monetization tidak bisa diajukan sebelum halaman punya konten.
