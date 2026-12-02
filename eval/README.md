# Eval harness: 10 tugas, diukur tokennya

Dibuat 2 Desember 2026 untuk menjawab satu pertanyaan: apakah aturan hemat token menurunkan biaya tanpa menurunkan hasil.

## Isi

- `tasks.py`: 10 tugas. Tujuh tanya-jawab tentang repo (jawaban ditulis ke JSON), tiga perbaikan bug di salinan berkas dengan tes otomatis.
- `run.py`: menjalankan tiap tugas sebagai sesi OpenCode terpisah, mencatat token input, output, cache, biaya, dan waktu.
- `compare.py`: membandingkan dua hasil.

## Cara pakai

```
python3 -I eval/run.py --label baseline
# ubah aturan di CLAUDE.md
python3 -I eval/run.py --label hemat
python3 -I eval/compare.py baseline hemat
```

Hasil mentah di `jobs/eval/<label>.json`, ikut folder `jobs/` yang di-gitignore. Tugas bisa dipilih dengan `--only 01,02`.

## Kenapa tugasnya kecil

Yang diukur bukan kepintaran model, tapi biaya menjalankan agen di repo ini. Tugas kecil membuat selisih token terlihat jelas, dan pemeriksanya deterministik: jawaban JSON dicocokkan, perbaikan bug diuji dengan tes.

## Batas

1. Sepuluh tugas tidak mewakili seluruh pekerjaan. Angka ini indikator, bukan jaminan.
2. Satu tugas bisa lulus karena tebakan. Tujuh tugas tanya-jawab membantu mendeteksi itu.
3. Model dan agen harus sama di kedua run, kalau tidak perbandingannya tidak sah.
