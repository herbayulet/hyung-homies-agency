---
name: edit-pov-sepeda
description: Alur edit footage POV sepeda (tanpa transkrip) menjadi Reels, story, dan foto Facebook, dikerjakan agen dari bahan mentah sampai finishing. Pakai saat video-editor mengerjakan konten sepeda milik pemilik. Draf.
---

# Alur edit POV sepeda (DRAF)

Status: draf, belum disetujui pemilik. Keputusan pemilik 2026-12-10: efek, filter, transisi, speed ramp, keyframe, dan finishing dikerjakan agen, bukan pemilik. Pemilik hanya menyediakan footage dan menyetujui sebelum unggah.

Pasangan skill ini: `hook-pov-sepeda` (pola hook dan gaya editan), dan butir 3a di `agents/creative-director.md` (QC).

## Pemilik pekerjaan

`video-editor` mengerjakan seluruh alur di bawah. `copywriter` memberi hook. `creative-director` meng-QC dan memveto. Tidak ada langkah manual di sisi pemilik selain mengunggah.

## Alur

1. **Bahan.** Footage mentah dari pemilik. Cek dengan `media_probe` atau `ffprobe`. Jangan menimpa sumber.
2. **Pilih bagian.** Tidak ada transkrip, jadi `moments.py` tidak dipakai. Ambil frame tiap 1 detik dengan ffmpeg, lihat framenya, tentukan `--start` dan `--dur` (15 sampai 30 detik). Catat alasannya di `jobs/<id>/agency/edit.md`.
3. **Dasar.** `python3 scripts/edit_pov.py <video> --start S --dur D --stabilize --hook "<teks>"`. Ini sudah mencakup: crop 1080x1920, stabilize (vidstab), hook di 3 detik pertama, dan loudness ke target -14 LUFS (satu putaran `loudnorm`, hasilnya belum diukur ulang, jadi nilai akhir dibuktikan `check.py` di langkah 5). Teks hook dibungkus otomatis per 20 karakter. Skrip menolak menimpa keluaran yang sudah ada.
4. **Speed ramp dan transisi (Jalur A, ffmpeg, sudah ada).**
   - Speed ramp: tambahkan `--ramp S-E:F` di langkah 3. Detik S sampai E (setelah dipotong) diputar dengan kecepatan F, 0.5 sampai 2.0. Audio ikut lewat `atempo`.
   - Transisi: `python3 scripts/edit_pov.py --join a.mp4 b.mp4 [c.mp4] --transition fade --xdur 0.5 --out x.mp4`. Transisi yang tersedia: fade, fadeblack, dissolve, wipeleft, wiperight, slideleft, slideright, circleopen, zoomin. Tiap klip harus sudah hasil `edit_pov.py` (1080x1920) dan lebih panjang dari 2 kali `--xdur`.
   - Warna: `--look hangat|sejuk|kontras|sinematik`. Empat preset saja, diterapkan sebelum teks hook supaya teks tidak berubah warna. Belum dinilai pada footage sepeda asli, jadi lihat framenya sebelum memakainya. Look khusus lewat file LUT belum ada.
   - Dorongan kamera pelan: `--zoom S-E:Z`, dari 1.0x ke Zx (1.05 sampai 1.5) antara detik S dan E hasil akhir (setelah ramp), dengan ease. Ini dorongan masuk saja, bukan keyframe umum. Kehalusan geraknya belum diuji pada video bergerak, hanya pada frame diam.
   - Keyframe umum (posisi, rotasi, opacity per waktu) belum ada. Tulis `diblokir`, jangan `selesai`.
   - Jalur B, Concat lewat MCP, tertahan sampai ada isolasi (lihat `docs/catatan/REVIEW-CONCAT.md`) dan tabel izin diubah pemilik.
5. **Finishing.** `python3 scripts/check.py <mp4>` (1080x1920, durasi, loudness). Ekstrak frame pada detik 0, 1, 3, dan akhir untuk bukti QC.
6. **QC.** `creative-director` memeriksa, termasuk butir 3a. `TOLAK` adalah veto, maksimal dua putaran perbaikan.
7. **Foto Facebook dan story.** Ambil frame paling tajam dari hasil langkah 5, crop sesuai format, tulis caption. Story memakai klip yang sama dipotong lebih pendek.
8. **Serah terima.** Tulis blok serah terima sesuai `serah-terima.md`. Tidak ada upload otomatis. Pemilik mengunggah sendiri.

## Aturan

- Teks publikasi berbahasa Indonesia untuk konten sepeda.
- Satu variabel per uji supaya `data-analyst` bisa membaca hasilnya.
- Kalau sebuah langkah tidak bisa dijalankan (alat belum ada), tulis `diblokir` beserta penyebabnya, bukan `selesai`.
