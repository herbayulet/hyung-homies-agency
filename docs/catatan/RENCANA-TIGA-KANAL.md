# Rencana tiga kanal dan urutan kerjanya

Tanggal: 30 November 2026. Usulan CEO agensi, menunggu keputusan pemilik.

## Ringkas

Tiga kanal boleh, tapi tidak dikerjakan bersamaan. Satu pipeline klip dipakai untuk dua kanal pertama. Kanal anak-anak dan drama AI butuh aset baru, jadi dikerjakan setelah ada pemasukan pertama.

Urutan: GTA VI, lalu podcast berlisensi, lalu anak-anak long-form, lalu drama AI.

## Angka yang menjadi patokan

- Rate kampanye GTA VI: $0.35 sampai $3.00 per 1K views, median $1.00.
- Platform mengambil 10 persen. Jadi $1.00 per 1K menjadi sekitar $0.90 bersih.
- Cap median per klip sekitar $150. Satu klip viral tidak menembus cap.
- Target $100 per bulan berarti sekitar 111 ribu views yang lolos review. Target $300 berarti sekitar 333 ribu.
- Satu klip bagus biasanya mencapai 20 sampai 100 ribu views. Artinya 10 sampai 20 klip per bulan adalah batas bawah yang wajar, bukan jaminan.
- Bayar datang sekitar 10 hari setelah klip disetujui, dan hanya kalau klien membayar platform.

## 1. GTA VI, jalur utama

Alasan: pipeline sudah terbukti (`moments.py`, `cut.py`, `check.py`), hak jelas lewat kampanye, dan pasar sedang ramai karena peluncuran.

Yang dikerjakan: daftar kampanye di `campaigns.md`, potong dari bahan kampanye resmi, gerbang lulus, unggah, catat 12/24/72 jam di scoreboard.

Batas: satu klip satu kampanye. Pemasukan naik dari jumlah klip, bukan dari menyebar klip yang sama ke banyak kampanye.

## 2. Podcast berlisensi, jalur kedua

Kenapa masuk akal: bahan potongannya sama bentuknya dengan klip GTA (obrolan panjang, satu momen tajam), jadi `moments.py` dan `cut.py` dipakai ulang tanpa perubahan.

Kenapa ditahan: tanpa izin tertulis atau program clipping resmi, klip podcast adalah pelanggaran hak dan akun kena strike. Fair use tidak menyelamatkan monetisasi.

Syarat masuk: ada podcast yang benar-benar membuka program clipping. Kalau tidak ada, jalur ini tidak dibuka.

## 3. Anak-anak, long-form 3 sampai 8 menit

Contoh yang dipelajari: "Lily and Bunny", 43 ribu subscriber, satu video 5 menit 22 detik, 139 juta views dalam 6 bulan. Itu bukan Shorts, dan trafiknya dari Browse, bukan dari subscriber.

Yang dibutuhkan, dan tidak bisa ditambal pipeline klip:

- karakter tetap yang konsisten lintas episode,
- vokal Inggris dan lagu sendiri, atau aransemen domain publik yang direkam sendiri,
- animasi yang layak untuk anak, artinya bukan potongan gameplay.

Risiko keras:

- iklan pada konten "made for kids" tidak dipersonalisasi, bayaran per view jauh di bawah gaming,
- komentar dimatikan, jadi sinyal engagement hilang,
- kebijakan YouTube soal konten massal dan repetitif menyasar tepat format ini, terutama versi AI,
- COPPA berlaku, salah menandai konten anak berisiko teguran.

Putusan: kanal terpisah, brand terpisah, dan baru dimulai setelah ada pemasukan dari kampanye. Bukan dikerjakan paralel dari hari pertama.

## 4. Drama AI gaya China (short drama vertikal)

Model aslinya bukan iklan YouTube. Drama pendek China dibayar lewat koin di aplikasi (ReelShort, DramaBox), dengan puluhan episode pendek dan cliffhanger di tiap akhir episode.

Kalau dibawa ke YouTube Shorts atau Facebook: butuh naskah berseri, konsistensi karakter, sulih suara, dan penandaan konten sintetis. Biayanya paling besar dari empat jalur ini, dan hasilnya paling tidak pasti, karena penonton harus percaya pada karakter buatan.

Putusan: dicatat sebagai ide, tidak dikerjakan sekarang. Layak dicoba setelah ada satu kanal yang stabil dan ada sisa waktu.

## Biaya server

Harga DigitalOcean yang dibaca hari ini, Droplet Basic: $6 untuk 1 GB, $12 untuk 2 GB satu vCPU, $24 untuk 4 GB dua vCPU, $48 untuk 8 GB empat vCPU.

`ffmpeg` 1080p butuh setidaknya dua vCPU, jadi $24 adalah titik masuk yang realistis. Transkripsi Whisper di CPU akan lambat di mesin itu, tapi cukup untuk satu video per hari.

Putusan: jangan beli sekarang. Laptop sanggup sampai otomatisasi benar-benar jalan 24 jam dan butuh jadwal sendiri. Beli $24 setelah payout pertama masuk, supaya biaya keluar dari pemasukan, bukan dari kantong.

## Adobe Stock

Sudah ada keputusannya di `RENCANA-KANAL-DAN-BATAS-MONETISASI.md`: uji 10 aset, tanpa nama merek, karakter, atau nama seniman. Nol aset dikerjakan sampai hari ini, jadi statusnya antre, bukan berjalan. Jangan dicampur dengan klip karena waktu produksinya berbeda jenis.

## Yang menghambat produksi hari ini

1. `yt-dlp` belum terpasang. Tanpa itu tidak ada bahan baru yang bisa diunduh.
2. Belum ada kampanye yang diikuti, jadi belum ada bahan yang boleh dipotong. Semua klip lama berstatus `TAHAN`.
3. Token platform belum ada, jadi unggah masih manual.

Satu saja dari tiga ini selesai, produksi bisa jalan.
