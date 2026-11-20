# Serah terima, gerbang, dan eskalasi

Format baku antar agen. Ringkas dengan sengaja: isi hanya yang dibutuhkan penerima. Ditulis ke `jobs/<id>/agency/` (klip) atau `usulan/<slug>.*.md` (kode).

## 1. Serah terima

Setiap agen yang menyerahkan hasil menulis ini di akhir berkasnya. Penerima membaca ini dulu, bukan seluruh percakapan.

```
Dari: <agen>   Ke: <agen>   Tugas: <id job atau slug>   Prioritas: biasa | cepat
Sudah: <hasil dalam 1 sampai 3 baris, dengan path berkas>
Diminta: <apa yang harus dikerjakan penerima, satu kalimat>
Standar lulus: <ukuran yang bisa diperiksa, misalnya "postcheck exit 0", "1080x1920">
Belum teruji: <hal yang tidak dijalankan, atau "tidak ada">
```

Aturan: tulis "belum teruji" apa adanya. Menulis "tidak ada" padahal ada yang terlewat dihitung sebagai laporan palsu.

## 2. Gerbang yang menolak secara default

Berlaku untuk `qa-engineer` dan `creative-director`. Keputusan awal selalu TOLAK atau KEMBALIKAN. Berubah jadi LOLOS hanya kalau setiap butir standar punya bukti.

```
Keputusan: LOLOS | TOLAK
Butir: <standar> -> <bukti: perintah dan hasilnya, atau path berkas> -> ok | gagal | tidak diperiksa
```

- Butir `tidak diperiksa` membuat keputusan tetap TOLAK. Tidak ada LOLOS bersyarat.
- Bukti adalah keluaran perintah atau isi berkas yang dikutip, bukan kalimat "sudah dicek".
- Penjaga tidak memperbaiki pekerjaan yang ditolaknya. Ia menulis penyebab, penerima yang memperbaiki.

## 3. Umpan balik penolakan

```
TOLAK percobaan <n> dari 2
Butir gagal: <standar> -> <bukti>
Perbaikan yang diminta: <satu kalimat per butir>
```

Penerima memperbaiki hanya butir yang disebut, lalu menyerahkan ulang dengan format serah terima.

## 4. Eskalasi

Setelah percobaan ke-2 tetap TOLAK, berhenti. Jangan percobaan ketiga.

```
ESKALASI <id atau slug>
Masalah: <satu kalimat>
Sudah dicoba: <perbaikan percobaan 1 dan 2, satu baris tiap percobaan>
Opsi: <ganti pendekatan | lewati klip | minta keputusan pemilik>
Rekomendasi: <satu opsi dan alasannya>
```

Untuk klip: `account-director` memutuskan ganti atau lewati. Untuk kode: `cto` memutuskan, tanpa menimpa veto `security-engineer` atau `code-reviewer`. Keputusan yang menyangkut uang, biaya, atau aturan keras naik ke pemilik lewat `telegram_bot.py kirim`.
