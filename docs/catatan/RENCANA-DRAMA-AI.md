# Rencana drama AI: amati, tiru, modifikasi

Tanggal: 30 November 2026. Bahan amatan: kanal `UfaLyaa_Ch`, Shorts `0cwNhiI3WvE`, dan 15 unggahan terakhirnya, dibaca hari ini.

## Apa yang sebenarnya berhasil di kanal itu

Kanal: 41,1 ribu subscriber. Klip yang diminta ditonton 2,22 juta kali, panjangnya **10 detik**, judul "Papanya jail guys", tag `#drama #ai #familiyvlog`.

Yang penting, dan ini membalik dugaan awal:

| Jenis konten | Contoh | Views |
|---|---|---|
| Adegan karakter, potongan pendek | "ada ada saja Erland", "Dad is so mischievous" | 380 ribu sampai 1,4 juta |
| Serial bersambung | "Arranged Marriage with a Cold CEO" Part 01 dan 02 | 29 ribu dan 43 ribu |

Jadi **sinetron bersambung justru kalah jauh** di kanal itu. Yang menang adalah karakter yang dikenal, dalam potongan 10 detik, tanpa alur panjang. Serialnya ada, tapi bukan mesin penontonnya.

Kesimpulan untuk kita: bangun karakter dulu, cerita belakangan. Membalik urutannya berarti mengulang kesalahan yang sudah terlihat di data mereka.

## Format yang ditiru

1. Panjang 8 sampai 12 detik. Bukan 30, bukan 60.
2. Satu karakter utama yang muncul di hampir semua klip. Di kanal itu namanya Erland.
3. Situasi sehari-hari yang relatable, bukan plot besar. Ayah jail, anak menggemaskan, kakak kesal.
4. Teks judul bahasa Inggris di atas, caption pendek, tag `#drama #ai`.
5. Emosi tunggal per klip: lucu, gemas, atau kesal. Tidak campur.

Yang **tidak** ditiru: karakter, nama, wajah, dan gaya visual mereka. Itu milik orang lain. Kita bikin karakter sendiri dengan aturan yang sama.

## Yang dibutuhkan untuk produksi

| Bagian | Alat | Biaya |
|---|---|---|
| Karakter konsisten | gambar AI dengan prompt tetap, lalu video pendek dari gambar itu | per panggilan API, belum ditetapkan |
| Suara | `edge-tts` sudah ada di requirements, gratis | 0 |
| Caption dan potong | `cut.py` dan `ffmpeg` sudah ada | 0 |
| Musik | bebas royalti atau tanpa musik dulu | 0 |
| Unggah | API YouTube, terkunci private sampai audit | 0 |

Mesin ini tidak punya GPU: i7-8650U, tanpa kartu grafis, 15 GB RAM. Jadi pembuatan video harus lewat layanan luar, dan itu satu-satunya pos biaya nyata di jalur ini.

## Kenapa 60 hari belum boleh dijanjikan

1. **Konsistensi karakter** adalah masalah tersulit. Wajah yang berubah antar klip langsung mematikan ilusi. Ini butuh uji dulu, bukan asumsi.
2. **Biaya per klip belum diketahui** sampai alat dipilih dan satu klip jadi.
3. **Penandaan konten sintetis wajib.** Ini drama AI, jadi labelnya tidak bisa dihindari, dan itu sudah diatur di `ATURAN-AKUN-DAN-KONTEN-SINTETIS.md`.
4. **Monetisasi bukan otomatis.** Syarat YouTube tetap 1.000 subscriber plus 10 juta views Shorts per 90 hari, dan peninjauan konten tidak autentik bisa menolak kanal yang terlihat diproduksi massal.

## Tahap yang saya usulkan

| Tahap | Isi | Lolos kalau |
|---|---|---|
| 0 | Satu klip uji 10 detik, karakter asli, bahasa Inggris | karakternya konsisten dan biaya per klip tercatat |
| 1 | Tujuh klip, satu per hari, satu karakter | median views di atas 3.000 |
| 2 | Dua klip per hari, mulai variasi situasi | median di atas 10.000 |
| 3 | Serial pendek 3 bagian dengan karakter yang sudah dikenal | penonton kembali ke bagian berikutnya |

Irama 1 sampai 2 klip per hari baru masuk akal di tahap 2. Di tahap 0 dan 1, satu klip sehari sudah cukup untuk belajar, dan lebih murah.

## Keputusan yang masih menggantung

1. **Bahasa dan pasar.** Kanal contoh itu berbahasa Indonesia dan menang di pasar Indonesia. Kalau target kita luar negeri, bahasa Inggris, dan RPM lebih tinggi tapi persaingan jauh lebih ramai. Ini keputusan pemilik, bukan keputusan teknis.
2. **Batas biaya pembuatan video.** Tanpa angka ini, produksi tidak bisa jalan harian.
3. **Posisi terhadap tiga kanal lain.** Ini kanal keempat, dan belum satu pun dari tiga yang berjalan. Kalau drama AI dikerjakan sekarang, GTA VI yang pipeline-nya sudah siap akan tertinggal.
