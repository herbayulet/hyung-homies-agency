# Operasi tanpa pemilik di depan laptop

Tanggal: 30 November 2026. Tujuan: agensi tetap jalan saat pemilik di daerah terpencil, dan pemilik hanya membaca laporan Telegram.

## Yang sudah otomatis sekarang

| Pekerjaan | Skrip | Pemicu | Butuh model? |
|---|---|---|---|
| Unggah ke Facebook Page | `scripts/unggah.py --kirim` | cron tiap 10 menit | tidak |
| Laporan harian ke Telegram | `scripts/harian.py --kirim` | cron 21:00 | tidak |
| Cari tren dan stream | `scripts/trends.py`, `scripts/streams.py` | cron pagi | tidak |
| Gerbang klip | `check.py`, `postcheck.py` | dipanggil `jadwal.py` dan `unggah.py` | tidak |

Semua di atas deterministik. Tanpa token dan tanpa koneksi model, biayanya nol.

## Yang belum otomatis, dan alasannya jujur

**Memilih momen dan menulis hook.** Ini butuh model bahasa. Dua cara:

1. Tanpa model: `moments.py` memilih dari skor sinyal, hook memakai pola dari `skills/hook-writer`. Gratis, tapi kualitasnya rata.
2. Dengan model sekali sehari: kandidat dan hook dipilih dengan pertimbangan. Biaya token per hari, dan batas biayanya belum kamu tetapkan.

Sampai nomor 2 diputuskan, produksi tetap setengah otomatis: klip disiapkan skrip, pemilihan akhirnya saya kerjakan saat sesi ini hidup.

**Join kampanye.** Platform mewajibkan pemilik akun yang join. Sekali per kampanye, biasanya berlaku 30 sampai 90 hari. Setelah join, klip bisa diproduksi tanpa kamu.

**Pembayaran.** Selalu ke rekeningmu lewat Whop atau PayPal. Saya tidak pernah memegang uang, tidak punya akses, dan tidak seharusnya punya.

## Crontab yang dipasang

Ganti `<repo>` dengan akar repo dan `<python>` dengan `.venv/bin/python`.

```
@reboot     cd <repo> && <python> -I scripts/telegram_bot.py run
*/10 * * * * cd <repo> && <python> -I scripts/unggah.py --kirim >> laporan/unggah.log 2>&1
0 21 * * *  cd <repo> && <python> -I scripts/harian.py --kirim >> laporan/harian.log 2>&1
```

`telegram_bot.py run` harus hidup supaya laporan terkirim, perintah `/kerja` diterima, dan tombol persetujuan push berfungsi.

## Rem pengaman

1. **Batas unggah per hari**: `unggah.py` default 3, bisa diturunkan dengan `--maks-per-hari 1`.
2. **Saklar berhenti**: buat berkas `~/.config/hyung-homies/pause`. Semua unggah langsung ditahan, antrean tetap utuh, laporan tetap dikirim. Hapus berkas itu untuk jalan lagi.
3. **Gerbang ulang saat unggah**: klip diperiksa lagi tepat sebelum terbit, bukan hanya saat masuk antrean.
4. **Hak wajib**: `jadwal.py` menolak klip berstatus `TAHAN`. Tidak ada jalan pintas.
5. **Batas token**: `gerbang.py` menolak commit yang memuat pola token.

## Yang harus kamu lakukan sekali, sebelum berangkat

1. Token Facebook, 15 menit, ikuti `docs/catatan/LANGKAH-FACEBOOK.md`.
2. Join satu kampanye, lalu tempel brief-nya. Saya simpan aturannya ke berkas sendiri.
3. Beli VPS, pasang crontab di atas, lalu tes satu `unggah.py --kirim` dengan klip uji.
4. Kirim pesan ke bot untuk memastikan laporan sampai.

Setelah empat itu, kamu tidak perlu membuka laptop. Kamu hanya menerima laporan dan, kalau perlu, membuat berkas `pause`.

## Biaya yang berjalan tanpa kamu

| Pos | Perkiraan | Catatan |
|---|---|---|
| VPS | $24 per bulan | DigitalOcean 4 GB, 2 vCPU |
| Token model | belum ditetapkan | kosong kalau produksi memakai jalur tanpa model |
| Platform | 0 | API resmi gratis |

## Batas kejujuran

- Laporan Telegram hanya sekuat angka yang masuk. Retensi butuh token API platform. Sebelum itu, laporan berisi views saja.
- Kalau kampanye menutup klip atau mengubah aturan, saya baru tahu saat dibaca. Laporan harian akan menyebutnya, tapi tidak ada yang bisa mencegah budget habis.
- Komentar penonton tidak dibalas otomatis. Membalas dengan model tanpa pengawasan adalah cara tercepat membuat akun terlihat bot.
- Tiga platform belum semua otomatis: YouTube dan TikTok masih butuh audit untuk publikasi penuh.
