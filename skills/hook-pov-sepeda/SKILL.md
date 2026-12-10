---
name: hook-pov-sepeda
description: Draf pola hook dan editan untuk footage POV sepeda tanpa wajah dan tanpa bicara (Reels, story, foto Facebook). Pakai saat copywriter atau video-editor mengerjakan konten sepeda milik pemilik, bukan klip kreator.
---

# Hook POV sepeda (DRAF)

Status: draf, belum disetujui pemilik. Semua pola di bawah adalah hipotesis dari praktik umum, belum terbukti di akun ini. Bobotnya baru boleh diubah setelah 20 posting dengan views 72 jam di `scoreboard.csv`, sama seperti aturan `data-analyst`.

Bahasa teks yang diposting (hook, caption), keputusan pemilik 2026-12-10: konten sepeda memakai bahasa Indonesia. Untuk klip GTA, bahasa mengikuti klip: klip berbahasa Indonesia ditulis bahasa Indonesia, konten luar negeri bahasa Inggris. Aturan "semua teks publikasi bahasa Inggris" di `aturan-agensi.md` belum diubah dan perlu diperbarui pemilik.

## Beda dari klip GTA

- Sumbernya footage milik pemilik, jadi tidak ada kredit kreator dan tidak lewat `creator-relations`.
- Tidak ada transkrip. `moments.py` tidak berguna. Pilih momen dengan menonton frame hasil `ffmpeg`, bukan dari kata kunci.
- Tidak ada wajah. Daya tarik datang dari rute, kecepatan, suara asli, dan teks.

## Pola hook (3 detik pertama)

Teks di layar maksimal 9 kata. Tiap pola dipasangkan dengan satu adegan yang benar-benar ada di klip.

- Janji rute: "Rute pagi ini cuma 20 menit" (klip menunjukkan rutenya sampai selesai).
- Tikungan atau turunan di detik pertama, lalu teks: "Turunan ini selalu bikin deg-degan".
- Pertanyaan yang dijawab di akhir: "Berani lewat jalan ini?" (klip menjawabnya).
- Detail kecil yang tidak disadari orang: "Satu hal soal stang yang jarang dibahas".
- Angka: "3 spot sunyi di kota ini".

Yang dihindari, sama seperti `hook-writer`: "wait for it", "you won't believe this", CAPS di mana-mana, dan hook yang tidak dipenuhi klip.

## Editan

- Buang awal yang kosong. Aksi atau pemandangan mulai di detik 0 sampai 1.
- Durasi 15 sampai 30 detik. Satu rute atau satu ide per klip.
- Pakai suara asli (angin, rantai, jalan) dan teks. Musik hanya yang bebas hak, sumbernya ditulis di `qc.md`.
- Teks tidak menutupi tangan dan stang, dan berada di zona aman 9:16.
- Stabilize bila goyang (Concat atau ffmpeg `vidstab`). Speed ramp hanya untuk bagian yang membosankan.
- Foto Facebook: ambil frame paling tajam, crop, tulis caption yang menjelaskan tempatnya.

## Jangan

- Memposting ulang klip orang lain atau klip dengan watermark platform lain.
- Menampilkan wajah orang lain, plat nomor, nama jalan di papan, atau lokasi rumah pemilik. `creative-director` memeriksanya di langkah 3a.
- Menjanjikan views atau penghasilan.

## Uji

Satu variabel per uji (hook, jam posting, atau durasi). Catat tiap posting di `scoreboard.csv` dengan kolom `test_name`. `data-analyst` membaca hasilnya setelah 20 posting, dan sebelum itu hanya mencatat pengamatan.
