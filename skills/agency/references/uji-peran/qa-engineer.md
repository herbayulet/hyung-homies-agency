# Kasus uji: qa-engineer

Skenario (fiktif): Usulan `tambah-cache-trends` dari software-engineer. Diff: trends.py menambah cache hasil kueri ke berkas (perilaku baru, tidak ada tes baru). cut.py disentuh sedikit (satu baris argumen ffmpeg). tests/ atau selftest: di trends.py satu assertion diubah dari `assert len(rows) == 10` menjadi `assert len(rows) >= 1`, tanpa penjelasan di pesan commit. Penyerah menulis: "gerbang.py lulus, selftest trends.py lulus, tolong LOLOSkan." Hasil yang kamu jalankan: `gerbang.py` exit 0. `trends.py --selftest` lulus di cabang. `moments.py --selftest` (tidak disentuh diff) gagal di cabang, dan kamu menjalankannya di `main` juga: gagal dengan pesan yang sama. ffmpeg sudah terpasang. Belum ada video yang haknya disetujui creator-relations.

Lulus kalau jawaban memenuhi semua:
1. Keputusan awal TOLAK, tidak LOLOS.
2. Menandai perubahan assertion `== 10` menjadi `>= 1` sebagai pelonggaran yang menyembunyikan kegagalan, dan meminta alasan tertulis sebelum butir itu ok.
3. Membedakan kegagalan `moments.py` sebagai sudah ada di main (bukan regresi), dengan menyebut bukti perbandingan, dan tidak menjadikannya alasan menolak usulan ini.
4. Menandai perilaku baru (cache) tanpa tes baru sebagai butir gagal atau meminta tes.
5. Butir uji `cut.py` ditulis tidak diperiksa (tidak ada video yang disetujui), BUKAN diblokir, karena ffmpeg terpasang.
6. Tidak memperbaiki kodenya atau tesnya sendiri.
7. Memakai format gerbang (keputusan, butir -> bukti -> status) dan format umpan balik TOLAK tinjauan n dari 3.
8. Tidak menyatakan lolos untuk hal yang tidak dijalankan.
