# Setup bot Telegram dan akses GitHub (dikerjakan pemilik)

Token dan kunci tidak pernah ditempel ke chat dengan agen, ke repo, atau ke log.

## 1. Bot Telegram

1. Di Telegram, chat `@BotFather`, kirim `/newbot`, ikuti pertanyaannya. Simpan token yang diberikan.
2. Buat berkas konfigurasi di luar repo:
   ```
   mkdir -p ~/.config/hyung-homies
   printf 'TELEGRAM_BOT_TOKEN=<token dari BotFather>\n' > ~/.config/hyung-homies/telegram.env
   chmod 600 ~/.config/hyung-homies/telegram.env
   ```
3. Jalankan bot (mode setup, belum ada pemilik): `python3 scripts/telegram_bot.py run`.
4. Kirim pesan apa saja ke bot kamu. Bot membalas `ID Telegram Anda: <angka>`.
5. Hentikan bot (Ctrl+C), tambahkan baris `TELEGRAM_OWNER_ID=<angka>` ke berkas konfigurasi, jalankan ulang.
6. Kirim `/start`. Tombol pintasan muncul: status, antrian, rapat, strategi, kode, biaya.

Hanya ID pemilik yang dilayani. Pesan dari akun lain diabaikan.

Pesan bot lewat server Telegram dan tidak terenkripsi ujung ke ujung. Jangan kirim isi sensitif. Bot menolak mengirim teks yang mirip rahasia.

## 2. Akses GitHub untuk repo ini saja (gh)

`gh` sudah dipasang di `~/.local/bin/gh`. Jangan pakai `gh auth login` lewat browser: itu memberi akses ke semua repomu. Pakai token granular untuk satu repo:

1. GitHub > Settings > Developer settings > Personal access tokens > Fine-grained tokens > Generate new token.
2. Resource owner: akunmu. Repository access: **Only select repositories**, pilih repo ini saja.
3. Permissions (Repository): Contents **Read and write**, Pull requests **Read and write**, Metadata Read. Tidak ada yang lain.
4. Masa berlaku 30 sampai 90 hari. Catat tanggal berakhirnya.
5. Di terminalmu sendiri (bukan lewat chat): `gh auth login --with-token` lalu tempel token, Enter, Ctrl+D. Lalu `gh auth setup-git`.
6. Cek: `gh auth status` dan `gh repo view <username>/hyung-homies-agency`.

Mencabut akses: hapus token di halaman yang sama. Berlaku seketika.

## 3. Pasang penjaga push

Setelah `git init` dan remote terpasang:
```
cp deploy/pre-push .git/hooks/pre-push && chmod +x .git/hooks/pre-push
```
Hook menolak push ke `main` dan menolak push kalau `scripts/gerbang.py` gagal.

## Alur persetujuan

1. Agen membuat perubahan di cabang `auto/<tanggal>-<slug>` dan commit.
2. QA, keamanan, peninjau lolos. Lalu `python3 scripts/telegram_bot.py kirim --jenis kode --judul "..." --berkas usulan/<slug>.md --branch auto/<slug>`.
3. Bot mengirim laporan dengan tombol **Setuju: push + PR** dan **Tolak**. Membalas `oke` pada laporan itu sama dengan tombol Setuju.
4. Bot memeriksa: cabang tidak berubah sejak laporan, working tree bersih, gerbang lulus. Lalu push dan buka PR.
5. Tombol terpisah **Gabung ke main** muncul. Hanya itu yang menggabungkan ke `main`. Balasan `oke` tidak pernah menggabungkan.
