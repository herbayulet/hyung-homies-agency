# Pipeline Adobe Stock: gambar dari AI, metadata siap unggah

Tanggal: 2 Desember 2026.

## Kenapa gambar dulu, bukan video

Gambar tidak butuh GPU, tidak butuh 34 GB model, dan tidak butuh kuota harian. Satu gambar bisa dijual berkali-kali tanpa kerja ulang. Video drama tetap jalan pelan di Flow, tapi pendapatan pertama lebih mungkin datang dari sini.

## Alur

1. Buka Google AI Studio (gratis), mode gambar.
2. Ambil satu entri dari `stock/paket-01-rumah.json`, tempel bagian `prompt`.
3. Unduh hasilnya, simpan sebagai `jobs/stock/out/<id>.jpg`, contoh `house-01.jpg`.
   AI Studio biasanya keluar sekitar 1024x1024 (1 MP), sedangkan Adobe menolak di bawah 4 MP. Perbesar dulu:

```
python3 -I scripts/stock.py upscale stock/paket-01-rumah.json jobs/stock/out --out jobs/stock/besar
```

   Perbesaran memakai Lanczos, jadi hanya memenuhi syarat ukuran, bukan menambah detail. Kalau AI Studio bisa memilih 2K atau 4K, pilih itu dan lewati langkah ini.
4. Setelah semua terkumpul, cek dan buat CSV:

```
python3 -I scripts/stock.py check stock/paket-01-rumah.json jobs/stock/besar
python3 -I scripts/stock.py csv stock/paket-01-rumah.json jobs/stock/besar --out jobs/stock/stock.csv
```

5. Unggah ke Adobe Stock Contributor, tempel judul dan kata kunci dari CSV, centang **Created using generative AI**.

Folder `jobs/` sudah di-gitignore, jadi gambarnya tidak masuk repo.

## Syarat yang dicek skrip

- JPEG, bukan PNG atau WebP.
- Minimal 4 megapiksel. Skrip menolak dan menyebut ukurannya.
- Nama berkas tanpa spasi.

## Syarat yang tidak bisa dicek skrip, periksa sendiri

- Tidak ada teks, logo, merek, atau watermark di dalam gambar.
- Tidak ada wajah orang nyata atau mirip orang nyata. Adobe meminta model release untuk orang yang dapat dikenali, dan AI tidak bisa memberikannya.
- Tidak meniru karakter atau karya berhak cipta.
- Tidak ada cacat AI yang mencolok: tangan, jendela miring, bayangan salah arah, teks acak.

## Aturan Adobe yang perlu diingat

- Karya AI wajib diberi tanda saat unggah. Kalau lupa, aset bisa ditolak atau akun kena peringatan.
- Review manual: penolakan itu normal, bukan tanda akun rusak. Perbaiki sesuai alasan yang diberikan.
- Royalti dibayar per unduhan, bukan per unggahan. Tidak ada jaminan angka.

## Menambah paket

Buat berkas baru di `stock/`, misalnya `paket-02-tekstur.json`, dengan bentuk yang sama: `id`, `title`, `prompt`, `keywords`. Maksimal 49 kata kunci, judul maksimal 200 karakter. Skrip menolak kalau melebihi.
