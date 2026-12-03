# Keputusan: batas biaya dan urutan prioritas

Tanggal: 30 November 2026. Diambil CEO agensi karena pemilik menyerahkan keputusan biaya. Pemilik bisa membatalkan kapan saja dengan satu kalimat.

## Keputusan 1: biaya generasi gambar dan video nol

Katalog model hari ini menunjukkan dua model dengan harga 0:

| Model | Jenis | Harga |
|---|---|---|
| `grok-imagine-image-2.0` | gambar | 0 |
| `grok-imagine-video-1.5-lite` | video | 0 |
| `grok-imagine-video-1.5` | video | 0 |
| `gemini-nano-banana-2.1` | gambar | $1,50 per juta token input, $7,50 output |
| `gemini-omni-1.2-flash` | video | $1,50 per juta token input, $9 output |
| `gpt-image-2.5-sunburst` | gambar | $8 input, $30 output |

Alasannya sederhana: selama ada jalur gratis, tidak ada alasan membayar untuk percobaan. Yang kita uji pertama adalah apakah formatnya bekerja, bukan apakah model termahal bagus.

Batasnya: model gratis biasanya punya watermark, antrean lambat, dan batas harian. Kalau tiga itu membuat hasilnya tidak layak tayang, kita berhenti. Kita **tidak** naik ke model berbayar tanpa bukti bahwa formatnya bekerja.

## Keputusan 2: batas token tetap di tingkat jelek

Sampai ada 20 posting selesai: model gratis, maksimal 10 giliran agen per hari, satu klip per dua hari.

Angka dasarnya dari pemakaian nyata: 1.775 giliran sepanjang riwayat, biaya tercatat $0. Sesi panjang seperti hari ini menghabiskan sekitar 226 ribu token input dan 31 ribu output. Sesi harian yang sempit harus jauh di bawah itu, dan 10 giliran adalah batas yang bisa dipertanggungjawabkan.

## Keputusan 3: urutan prioritas

| Urutan | Jalur | Biaya marjinal | Status |
|---|---|---|---|
| 1 | GTA VI, klip kampanye | hampir nol, hanya token hook | pipeline siap, tertahan token platform dan konfirmasi sumber |
| 2 | Drama AI, uji 1 klip | nol selama model gratis dipakai | belum mulai |
| 3 | Podcast berlisensi | nol, pipeline sama | menunggu kampanye resmi |
| 4 | Anak-anak long-form | aset animasi, belum bisa nol | ditunda |

GTA VI di atas bukan karena lebih menarik, tapi karena biaya tambahannya paling kecil dan jalurnya paling pendek ke uang pertama.

## Keputusan 4: drama AI berbahasa Inggris

Alasan: pemilik minta pasar luar negeri, dan RPM bahasa Inggris lebih tinggi dari Indonesia. Konsekuensinya lebih berat, karena kanal contoh yang kita amati menang di pasar Indonesia. Jadi kalau nanti gagal di pasar Inggris, penyebabnya bisa bahasa, bukan format. Itu harus dicatat supaya tidak salah kesimpulan.

## Keputusan 5: kapan naik tingkat

Naik ke model berbayar hanya kalau salah satu ini benar:

- median 7 hari di atas 3.000 views per klip, atau
- satu klip melewati 50 ribu views, atau
- ada pemasukan pertama yang tercatat berstatus `paid`.

Sebelum itu, biaya generasi tetap nol, dan yang dinaikkan adalah jumlah percobaan, bukan harganya.

## Yang bisa membatalkan keputusan ini

1. Model gratis menghasilkan video berwatermark besar atau tidak bisa dipakai komersial. Kalau begitu, drama AI berhenti sampai ada anggaran.
2. Pemilik menetapkan angka dolar yang berbeda.
3. Kanal kena teguran karena konten sintetis tanpa penandaan. Kalau itu terjadi, drama AI berhenti total, bukan diperbaiki.

## Koreksi 2 Desember 2026

Daftar model gambar dan video bergaya `grok-imagine-*` dengan harga 0 di atas **tidak tersedia lewat langganan OpenCode Go**. Pada 2 Desember endpoint `https://opencode.ai/inference/go/openai/v1/models` hanya mengembalikan model teks dan embedding. Jangan mengandalkan Keputusan 1 sebagai jalur generasi gambar dan video gratis sebelum ada bukti endpoint media yang bisa dipanggil. Jalur yang berlaku: Flow gratis (lihat `2026-12-01-jalur-sah-drama.md`) atau API media berbayar kecil yang diuji OpenCode di Toonflow.
