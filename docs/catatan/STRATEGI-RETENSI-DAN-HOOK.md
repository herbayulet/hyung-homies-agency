# Kanon retensi, hook, dan peran data

Tanggal: 30 November 2026. Ini ringkasan strategi yang sudah kita pakai, ditulis supaya tidak hilang dari ingatan. Angka riset berasal dari `docs/catatan/RISET-SOCMED-DAN-DISTRIBUSI.md`, dibaca 2026-11-25.

## 1. Kenapa tiga detik pertama yang menentukan

Platform tidak menilai "bagus" atau tidak. Platform menilai apakah orang berhenti scroll. Yang bisa kita kendalikan hanya empat hal: tiga detik pertama, panjang klip, pilihan topik, dan kecepatan iterasi setelah data masuk. Sisanya milik algoritma.

Angka yang jadi patokan:

- Instagram: Reels yang lolos distribusi punya retensi median sekitar 54 persen di detik ke-3. Yang gagal sekitar 28 persen. Selisih terbesar terjadi di 1,5 detik pertama, bukan di detik ketiga.
- Umpan acak (Kuaishou, 2022): median play hanya 2,1 detik, dan 37 persen bertahan sampai 3 detik. Ini kondisi paling dekat dengan penonton yang tidak mengenal kita.
- Target kerja internal: skip rate 3 detik di bawah 30 persen. Ini target kita sendiri, bukan angka resmi platform, dan tidak boleh dikutip sebagai fakta.

Kesimpulan operasional: hook harus sudah terlihat dan terbaca sebelum detik 1,5. Kalau penonton harus menunggu teks muncul, kita sudah kalah.

## 2. Aturan klip

| Aturan | Nilai |
|---|---|
| Hook muncul | segera, jangan ada jeda intro |
| Hook selesai terbaca | sebelum 1,5 detik |
| Panjang teks hook | 3 sampai 9 kata |
| Durasi klip | 20 sampai 40 detik |
| Isi | satu ide, satu momen, satu emosi |
| Akhir klip | potong sebelum momen selesai, biar memicu tonton ulang |
| Bahasa | Inggris untuk teks yang terbit |
| Larangan | clickbait yang tidak dibayar klipnya, "wait for it", "watch till the end", huruf kapital semua |

Hook harus dibayar oleh isi klip. Kalau hook bilang tiga hal, tiga hal itu harus muncul. Ini bukan soal etika saja, retensi 3 detik yang tinggi lalu penonton kabur di detik 5 tetap dihitung sebagai klip buruk.

## 3. Angka yang dicatat tiap posting

Empat angka manual per posting, tidak lebih:

1. `views` pada 12, 24, dan 72 jam.
2. `skip3s`: persen penonton yang bertahan sampai detik 3.
3. `watch_s`: rata-rata detik ditonton.
4. `full_pct`: persen penonton yang menonton sampai habis.

Semuanya masuk `scoreboard.csv` lewat `scripts/scoreboard.py`. Retensi hanya bisa dibaca setelah token API platform ada. Sebelum itu, catat manual dari aplikasi.

## 4. Tabel keputusan

Dibaca setelah minimal 20 posting selesai. Di bawah itu, semua kesimpulan hanya kebetulan.

| Gejala | Yang diubah |
|---|---|
| skip3s di atas 40 persen | ganti jenis hook, bukan ganti topik |
| skip3s bagus, watch_s di bawah 40 persen durasi | klip terlalu panjang, potong 5 sampai 8 detik |
| watch_s bagus, views rendah | masalah distribusi atau topik, bukan hook |
| full_pct di atas 60 persen tapi views rendah | klip terlalu pendek dan topiknya sempit, cari topik lebih luas |
| satu jenis hook menang jauh | jadikan pola, ulang 3 kali sebelum percaya |

## 5. Irama iterasi

Satu klip adalah satu hipotesis. Tulis hipotesisnya satu baris sebelum posting, contoh: "hook pertanyaan lebih baik dari hook angka untuk momen polisi". Setelah 72 jam, jawab di `learning.md`.

Satu minggu minimal lima jenis hook berbeda. Mengulang hook yang sama lima kali bukan uji, itu cuma produksi.

## 6. Yang tidak dikendalikan

- Jumlah penonton yang dilempar algoritma.
- Kampanye yang budgetnya habis.
- Penonton Indonesia yang tidak dihitung kampanye Tier 1.
- Perubahan kebijakan platform.

Kalau satu dari empat ini berubah, angka turun tanpa hook kita memburuk. Jangan salah menyalahkan hook.

## 7. Peran data: satu orang, tiga tahap

Kebutuhan nyata bukan tiga agent terpisah, tapi satu peran yang berubah tugas sesuai jumlah data.

| Tahap | Jumlah posting | Kerja | Nama pekerjaan |
|---|---|---|---|
| 1 | 0 sampai 19 | pastikan angka tercatat lengkap dan benar, jaga hipotesis per klip | disiplin pengukuran |
| 2 | 20 sampai 99 | median per platform, per pilar, per jenis hook, tabel keputusan di atas | analis (DA) |
| 3 | 100 ke atas | model peramalan: efek jenis hook, jam unggah, panjang klip, platform; interval keyakinan | ilmuwan data (DS) |
| sampingan | kapan saja | satu halaman mingguan: angka, satu keputusan, satu hal yang dihentikan | BI |

Alasannya: di bawah 100 posting, model peramalan hanya menghasilkan angka yang terdengar pintar dan salah. Yang bisa dipercaya baru sebaran masa lalu, dan itu sudah dikerjakan `scripts/prediksi.py`, yang menolak menjawab kalau posting di bawah 20.

Kalau pemilik tetap ingin tiga agent terpisah, biayanya token tiga kali dan tiga laporan yang saling bertentangan. Satu peran dengan tiga tahap memberi hasil yang sama dengan biaya sepertiga.

Pemilik peran ini: `agents/data-analyst.md`.
