# Video AI tanpa GPU sendiri: jalur gratis yang benar-benar jalan

Tanggal: 1 Desember 2026.

## Kenapa laptop ini tidak bisa menjalankan model video

Laptop: Intel i7-8650U, RAM 15 GB, grafis Intel UHD 620 (GPU terpadu, tanpa CUDA), swap 4 GB. Tidak ada GPU diskrit.

Model video terbuka sekecil apa pun butuh memori GPU khusus. Wan 2.2 TI2V-5B, yang termasuk ringan, butuh sekitar 16 GB VRAM dan tambahan 11 sampai 20 GB RAM saat resolusi 720p. Di mesin ini, CPU akan dijadikan pengganti GPU lewat RAM, dan hasilnya berjam-jam untuk satu klip 5 detik. Itu bukan jalan yang masuk akal untuk produksi harian.

## Kenapa orang bisa bikin video AI "cuma modal HP"

Bukan model di HP. Aplikasi seperti Kling, Hailuo, PixVerse, CapCut, dan Gemini menjalankan model di server mereka, HP hanya mengirim prompt dan menerima hasil. Kuota gratis mereka yang dipakai, bukan tenaga HP.

Artinya yang kita butuhkan bukan HP atau laptop kuat, tapi **komputer orang lain yang gratis**. Itu yang dipakai jalur di bawah.

## Tiga jalur, dari yang paling murah

| Jalur | Biaya | Kecepatan | Kualitas | Catatan |
|---|---|---|---|---|
| Colab/Kaggle gratis + Wan 2.2 | Rp0 | 4 sampai 8 menit per shot 5 detik | 480p, gerak wajar, tanpa audio | Apache 2.0, boleh komersial, sesi bisa terputus |
| Flow gratis | Rp0 | 1 sampai 3 menit per shot | 720p, paling bagus | 50 kredit/hari, 5 shot, manual |
| Gemini API | sekitar Rp9.000 per shot | 1 menit | 720p | otomatis, tapi lewat batas Rp15.000/hari |

## Cara pakai jalur Colab

1. Di Studio Drama, isi konteks dan shot, lalu tekan **Ekspor untuk Colab**. Hasilnya `jobs/studio/<slug>/wan_jobs.json`.
2. Unggah folder `jobs/studio/<slug>/` ke Google Drive di `MyDrive/studio/<slug>/`.
3. Buka `notebooks/wan-colab.ipynb` di Colab, pilih runtime T4 GPU gratis, jalankan sel dari atas.
4. Notebook mengunduh model 10 GB sekali, lalu membuat tiap shot dari gambar acuan dan prompt. Hasilnya ditulis ke `shots/NN.mp4` di Drive.
5. Unduh hasilnya ke folder proyek lokal, tandai selesai di Studio, ambil frame akhir, rakit episode.

Kaggle jadi cadangan yang lebih stabil: 30 jam GPU per minggu, P100 16 GB. Langkahnya sama, cukup unggah notebook dan dataset proyek.

## Batas yang harus diterima

1. **Kualitas di bawah Flow.** 480p dan gerak lebih kaku. Untuk Reels masih layak, tapi bukan setara Veo.
2. **Tanpa audio.** Narasi tetap dari `edge-tts` lewat `episode.py`.
3. **Konsistensi karakter lebih lemah.** Start frame membantu, tapi wajah bisa bergeser antar shot.
4. **Sesi Colab gratis bisa terputus** saat antrean padat. Notebook melewati shot yang sudah ada, jadi tinggal jalankan ulang.
5. **Belum diuji di mesin ini.** Tidak ada GPU untuk menguji. Skrip notebook mengikuti perintah resmi repo Wan 2.2, tapi error pertama mungkin perlu penyesuaian.

## Yang sengaja tidak dipakai

- Layanan gratis Kling, Hailuo, PixVerse, Pika: lisensi gratisnya untuk penggunaan pribadi atau berwatermark, berisiko untuk akun yang mau dimonetisasi.
- Model video lokal di CPU: terlalu lambat untuk produksi harian, dan RAM mesin ini sudah tipis.
