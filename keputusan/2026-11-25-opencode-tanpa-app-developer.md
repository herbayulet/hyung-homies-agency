# 2026-11-25: hanya OpenCode, tanpa app developer, Adobe Stock

## Keputusan

1. Proyek berjalan penuh di OpenCode. `CLAUDE.md` dihapus dan isinya menjadi `AGENTS.md` biasa. Satu berkas konteks, tidak ada symlink.
2. Tidak ada pendaftaran app developer Instagram, TikTok, atau YouTube untuk sekarang. Angka retensi dicatat manual dari dashboard ke `scoreboard.csv`.
3. Jalur Adobe yang dipertimbangkan adalah Adobe Stock, bukan plugin Creative Cloud Marketplace.
4. Metrik yang diukur mulai sekarang: `skip3s`, `watch_s`, `full_pct`, plus `length_sec`, `hook`, `pillar` di setiap posting.

## Alasan

- Dua sistem konteks (Claude Code dan OpenCode) membuat berkas dan instruksi bercabang. Satu berkas lebih mudah dijaga.
- App developer bukan aplikasi yang dipasang di ponsel. Itu kredensial OAuth supaya skrip bisa membaca analitik akun sendiri. Tanpa itu, angka tetap bisa dicatat manual. Keputusan pemilik: lewati dulu.
- Adobe Stock menjual aset, sedangkan Marketplace menuntut plugin yang lolos review. Tidak ada bayaran per unduhan di kedua jalur, jadi Stock lebih dekat ke pekerjaan agensi.
- Tiga metrik retensi resmi sudah tersedia di dashboard masing-masing platform. Yang dibutuhkan hanya disiplin mencatat, bukan API.

## Batas

- Tanpa API, data tidak otomatis dan tidak bisa ditarik untuk 30 posting sekaligus. Setelah 20 posting, putuskan ulang apakah API layak.
- Nama metrik per platform berbeda dan bisa berubah. Perbarui bila dashboard berubah.
- Angka manual rawan salah ketik. `scoreboard.py` hanya memeriksa rentang 0 sampai 100 dan nilai negatif.

## Pemilik

Pemilik (komisaris). Pelaksana: agen utama OpenCode.

## Tinjau ulang

Setelah 20 posting pertama, atau 2026-12-16, mana yang lebih dulu.
