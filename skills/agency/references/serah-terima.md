# Serah terima, gerbang, dan eskalasi

Melengkapi "Format serah-terima" di `aturan-agensi.md`: balasan ke pemanggil tetap maksimal 10 baris. Blok di bawah ditulis di akhir berkas hasil (`jobs/<id>/agency/<berkas>.md` atau `usulan/<slug>.*.md`), bukan di balasan.

## 1. Serah terima

Penerima membaca blok ini dulu, bukan seluruh percakapan.

```
Serah terima
Dari: <agen>   Ke: <agen>   Tugas: <id job atau slug>
Sudah: <hasil dalam 1 sampai 3 baris, dengan path berkas>
Diminta: <yang harus dikerjakan penerima, satu kalimat>
Standar lulus: <ukuran yang bisa diperiksa, misalnya "postcheck exit 0", "1080x1920">
Belum teruji: <hal yang tidak dijalankan, atau "tidak ada">
```

Tulis "belum teruji" apa adanya. "Tidak ada" padahal ada yang terlewat dihitung laporan palsu.

## 2. Gerbang yang menolak secara default

Berlaku untuk `qa-engineer` dan `creative-director`. Keputusan hanya dua: `LOLOS` atau `TOLAK`. Awalnya selalu `TOLAK`.

```
Keputusan: LOLOS | TOLAK
Butir: <standar> -> <bukti> -> ok | gagal | tidak diperiksa | diblokir
```

- `LOLOS` hanya kalau semua butir `ok`, masing-masing dengan bukti.
- Bukti: keluaran perintah, atau isi berkas yang dikutip. Butir visual (hook tampil, caption tidak menutupi aksi) dibuktikan dengan berkas: ekstrak frame, misalnya `ffmpeg -i klip.mp4 -vf fps=1 jobs/<id>/agency/qc-frames/%02d.png`, lalu satu kalimat pengamatan per frame dengan nama berkasnya. Tanpa berkas, butir itu `tidak diperiksa`.
- `tidak diperiksa`: keputusan tetap `TOLAK`, dan penyerah menjalankan yang kurang pada putaran berikutnya.
- `diblokir`: butir tidak bisa dijalankan karena lingkungan, misalnya `ffmpeg` belum terpasang. Keputusan `TOLAK`, tidak dihitung sebagai tinjauan, dan tidak ada putaran perbaikan karena kodenya bukan sumber masalah. Langsung eskalasi ke pemilik (bagian 4).
- `TOLAK` adalah veto. Tidak ada yang menimpanya, termasuk `account-director` dan `cto`. Veto hanya hilang kalau penyerah memperbaiki dan penjaga yang sama meninjau ulang lalu menulis `LOLOS`.
- Penjaga tidak memperbaiki pekerjaan yang ditolaknya. Ia menulis penyebab, penyerah yang memperbaiki.

## 3. Umpan balik penolakan

```
TOLAK tinjauan <n> dari 3
Butir gagal: <standar> -> <bukti>
Perbaikan yang diminta: <satu kalimat per butir>
```

Maksimal dua putaran perbaikan, jadi paling banyak tiga tinjauan: tinjauan 1, perbaikan, tinjauan 2, perbaikan, tinjauan 3. Penyerah memperbaiki hanya butir yang disebut. Mengganti hook termasuk satu putaran perbaikan biasa.

## 4. Eskalasi

Dibuat setelah tinjauan ke-3 ditolak, atau saat ada butir `diblokir`.

```
ESKALASI <id atau slug>
Masalah: <satu kalimat>
Sudah dicoba: <satu baris per putaran>
Opsi: <dari daftar di bawah>
Rekomendasi: <satu opsi dan alasannya>
```

- Klip, pemutus `account-director`: lewati klip, atau ambil momen lain sebagai job baru dari langkah 4 urutan kerja. Keputusan ini tidak mencabut veto klip yang ditolak.
- Kode, pemutus `cto`: tinggalkan usulan, atau `code-engineer` membuat usulan baru dengan pendekatan lain di cabang baru. `cto` tidak menimpa veto `security-engineer`, `code-reviewer`, atau `qa-engineer`.
- Ke pemilik, untuk `diblokir` oleh lingkungan dan untuk keputusan yang menyangkut uang, biaya, atau aturan keras: `python3 scripts/telegram_bot.py kirim --jenis status --judul "..." --berkas <berkas eskalasi>`.
