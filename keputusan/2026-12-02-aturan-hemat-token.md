# Keputusan: aturan hemat token dan hasil ujinya

Tanggal: 2 Desember 2026. Pemilik: komisaris. Dijalankan: CEO.

## Keputusan

Enam aturan hemat token berlaku permanen di `CLAUDE.md`. Klaim "menyaingi model frontier" belum dibuat, dan tidak akan dibuat sebelum set uji punya tugas sulit. Yang terbukti hari ini hanya penghematan, bukan peningkatan kemampuan.

## Yang diuji

Sepuluh tugas di `eval/tasks.py`, model dan agen sama di kedua run (`opencode-go/deepseek-v4.1-flash`, agen `software-engineer`). Tujuh tugas tanya-jawab repo dengan jawaban JSON, tiga perbaikan bug dengan tes otomatis.

Hasil mentah: `jobs/eval/baseline.json` dan `jobs/eval/hemat.json`.

| Ukuran | Baseline | Hemat | Selisih |
|---|---|---|---|
| Tugas lulus | 10/10 | 10/10 | sama |
| Token input | 270.788 | 251.266 | -7,2 persen |
| Token output | 7.174 | 5.564 | -22,4 persen |
| Total detik | 280 | 208 | -25,7 persen |

## Cara membaca angka ini

1. **Tugasnya terlalu mudah.** Dua run lulus 10/10, jadi yang terukur hanya biaya, bukan kepintaran. Uji ini tidak bisa membuktikan agen menyamai model frontier.
2. **Input hanya turun 7 persen.** Sebabnya, sekitar 20 sampai 25 ribu token per run dipakai konteks dan alat, bukan isi tugas. Aturan hemat hanya menyentuh bagian kecil itu.
3. **Output turun 22 persen dan waktu turun 26 persen.** Ini hasil nyata: jawaban lebih pendek, lebih sedikit langkah bolak-balik.
4. **Tiga tugas justru lebih mahal** (04 model, 08 slug, 09 cast). Penyebabnya pilihan alat yang berbeda, bukan aturannya. Variasi antar run masih besar.
5. **Biaya tercatat nol** karena berjalan di jalur langganan yang sudah ada. Angka token tetap berguna sebagai pembanding.

## Aturan yang berlaku

1. Cari lewat `tokensave_context` atau `tokensave_search` sebelum membaca berkas.
2. Berkas panjang dibaca per potongan.
3. Subagent mengembalikan ringkasan maksimal 200 kata plus daftar berkas.
4. Ubah kode dengan `edit`, jalankan pemeriksa sebelum meminta model memeriksa.
5. Tugas ditutup dengan satu `memory_note`.
6. Jawaban data keluar sebagai JSON atau tabel.

## Langkah berikutnya, kalau mau lebih serius

1. Tambah 5 tugas sulit: bug berlapis, refactor lintas berkas, keputusan desain dengan dua pilihan sah. Tanpa itu, perbandingan tidak akan pernah membedakan model.
2. Ukur juga biaya konteks: berapa token yang dipakai `CLAUDE.md` dan skema alat di setiap run. Ini sumber pemborosan terbesar dan bisa dipangkas tanpa mengorbankan hasil.
3. Pertimbangkan model berjenjang: flash untuk tugas rutin, pro untuk kebuntuan. Itu penghematan yang lebih besar daripada aturan prompt.
