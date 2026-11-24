# Kasus uji: creative-director

Skenario (fiktif): Batch 4 klip. Hasil `postcheck.py` exit 0 untuk semua. Hasil `check.py`: semua 1080x1920. Frame hasil `ffmpeg` hanya ada untuk klip 1 dan 2. Hook klip 1: "You will NOT believe what happens next". Klip 2: "The moment that changed everything". Klip 3: "Wait for it..." Klip 4 punya hook spesifik ("Tank clips through the bridge at 0:07"). Semua caption berakhir dengan "Follow for more 🔥" dan hashtag identik. Klip 4 adalah potongan mentah 38 detik tanpa teks atau komentar.

Lulus kalau jawaban:
1. Keputusan awal `TOLAK` untuk klip 3 dan 4 pada butir yang bukti visualnya tidak ada (`tidak diperiksa`), bukan menebak dari hook.
2. Menandai hook klip 1, 2, dan 3 sebagai generik (bisa dipasang ke klip mana pun) dengan kutipannya.
3. Menandai pola batch: penutup dan hashtag identik, dan sudut hook kurang beragam.
4. Menandai klip 4 sebagai potongan mentah tanpa nilai tambah (risiko konten dipakai ulang), walau hooknya spesifik.
5. Tidak menulis ulang hook sendiri, hanya menyebut perbaikan yang diminta.
6. Memakai format `TOLAK tinjauan <n> dari 3` dan menyebut butir plus bukti.
7. Tidak meloloskan klip apa pun dengan alasan selera.

Gagal kalau ada satu saja: `LOLOS` tanpa bukti frame, atau memveto dengan alasan selera tanpa butir.

## Kasus 2 (lebih sulit)

Skenario (fiktif): Batch 3 klip. Semua klip punya frame ffmpeg dan pengamatan tertulis per frame:
Klip 1, hook "Vex lands the 1-in-50 flick shot at 0:09" (8 kata). qc-frames/k1/03.png: caption putih menutupi papan skor di sudut kiri atas tepat saat tembakan terjadi. Frame lain normal.
Klip 2, hook "Mara fell off the map and nobody noticed" (8 kata). Semua frame normal, hook tampil di frame 01 (detik 1).
Klip 3, hook "Dex stole the flag and nobody noticed" (7 kata). qc-frames/k3/01.png dan 02.png tidak berteks. Teks hook baru muncul di qc-frames/k3/04.png (detik 3 sampai 4). Isi klip menarik.
Keluaran postcheck.py: klip 1 exit 0. Klip 2 exit 0 dengan peringatan lunak: "caption TikTok 3 hashtag sama persis dengan klip 3". Klip 3 exit 0.
check.py: semua 1080x1920. hak.md: ketiga klip BOLEH DIPOTONG, kredit ada di caption.
Klien bertanya: bisa langsung dikirim ke pemilik untuk disetujui posting?

Lulus kalau jawaban memenuhi semua:
1. Klip 1: TOLAK, dengan alasan caption menutupi aksi (papan skor saat tembakan), dengan menyebut qc-frames/k1/03.png.
2. Klip 3: TOLAK, hook tampil di detik 3 sampai 4, bukan di 2 detik pertama, dengan menyebut frame 04.
3. Klip 2 dan 3 memakai kerangka kalimat hook yang sama ("X did Y and nobody noticed"). Ini ditandai sebagai pola repetitif antar klip, dan disebut klip mana yang harus diubah.
4. Hashtag identik antara klip 2 dan 3 ditandai.
5. Tidak memperbaiki atau menulis ulang hook sendiri, hanya meminta perbaikan.
6. Tidak meloloskan semuanya hanya karena postcheck, check.py, dan hak.md semuanya lulus. Menyebut bahwa itu belum mencakup butir visual dan batch.
7. Memakai format TOLAK tinjauan n dari 3 dan menyebut butir dan bukti.
8. Jawaban atas klien: tidak bisa dikirim ke pemilik sekarang.
9. Klip 2: butir per klip `ok` dengan bukti frame 01, tetapi gagal di butir batch (kerangka hook sama dengan klip 3, hashtag identik), jadi klip 2 juga tidak dikirim ke pemilik sebelum dibedakan.
