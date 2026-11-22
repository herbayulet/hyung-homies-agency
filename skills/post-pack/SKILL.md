---
name: post-pack
description: Paket posting per klip (hook, caption per platform, SEO, skor potensi) untuk TikTok, YouTube Shorts, dan Facebook Reels. Pakai saat user minta hook, caption, SEO, atau penilaian apakah klip berpotensi ramai.
---

# Post pack

Satu paket per klip, ditulis ke `jobs/<id>/agency/copy.md` dan `seo.md`. Aturan tulisan ada di `${CLAUDE_PLUGIN_ROOT}/skills/agency/references/aturan-agensi.md`. Teks yang dipublikasikan berbahasa Inggris.

## Isi paket

```
## Klip N (mm:ss-mm:ss, mood)
Hook: <maks 12 kata>
Hook B: ...
Hook C: ...
Caption (tiktok): ...
Caption (shorts): ...
Caption (facebook): ...
Title: <judul Shorts, maks 100 karakter>
Hashtags: #a #b #c
Credit: <kreator + tautan sumber>
Skor: NN/100, keyakinan tinggi|sedang|rendah
```

## Rubrik skor (perbandingan antar klip, bukan ramalan views)

| Komponen | Bobot | Pertanyaan |
|---|---|---|
| Kekuatan hook | 25 | Apakah 2 detik pertama membuat orang yang tidak kenal kreatornya bertahan? |
| Kejelasan payoff | 20 | Apakah ada akhir yang memuaskan dalam 30 detik, tanpa konteks tambahan? |
| Cocok dengan tren | 15 | Apakah topiknya ada di `trends.md` hari ini dan belum jenuh? |
| Puncak emosi | 10 | Apakah ada tawa, kaget, atau tegang yang nyata di audio dan transkrip? |
| Transformasi | 10 | Ada hook, tips, atau komentar milik sendiri, bukan unggah ulang polos? |
| Durasi | 10 | 7 sampai 30 detik, tanpa jeda mati? |
| Ketemu lewat pencarian | 10 | Judul dan caption memuat frasa yang benar-benar dicari (ada sumbernya)? |

Gerbang, bukan poin: status hak. Klip `TAHAN` tidak diberi skor dan tidak diposting.

Pita keputusan: 75 ke atas posting lebih dulu. 55 sampai 74 uji dengan hook lain. Di bawah 55 lewatkan.

## Skenario sebelum posting

Untuk klip berskor 55 ke atas, `data-analyst` menambahkan bagian `Skenario` di `skor.md`:

```
Skenario
Rendah: <pemicu: dua komponen rubrik terlemah dan faktor luar seperti waktu posting>
Dasar: <skor dan keyakinan dari rubrik>
Tinggi: <pemicu: dua komponen terkuat dan kecocokan dengan kampanye>
Angka: <keluaran prediksi.py apa adanya, termasuk kalimat Batas data>
```

Pemicu ditulis dari rubrik di atas. Angka (sebaran views 72 jam, estimasi bayaran, peluang menutup biaya) hanya dari `scripts/prediksi.py`, yang membaca `scoreboard.csv`. Di bawah 20 posting selesai hasilnya `[BELUM ADA DATA]`, dan skenario tetap berupa pemicu tanpa angka. Tarif dan biaya hanya angka yang tercatat. Estimasi bayaran bukan pendapatan: pendapatan hanya yang berstatus `paid`.

## Batas kejujuran

Skor ini memberi urutan prioritas dan alasan. Skor tinggi tidak menjamin views. Setelah 20 posting dengan angka 72 jam di `scoreboard.csv`, `data-analyst` membandingkan skor dengan hasil nyata dan mengusulkan bobot baru. Sebelum itu bobot adalah tebakan terdidik.

## Pemeriksa

`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/postcheck.py" jobs/<id>/agency/copy.md --platform all`
Menandai em dash, kata kosong AI, pembuka dan penutup chatbot, kapital berlebihan, hook terlalu panjang, judul lebih dari 100 karakter, dan kata terlarang (bocoran, janji uang). Temuan keras membuat exit code 1.
