# 2026-11-25: posting dan penjadwalan diserahkan ke agen

## Keputusan

Pemilik menyerahkan posting ke platform kepada agen. Aturan keras lama, "tidak ada upload otomatis, pemilik mengunggah sendiri", dicabut pada tanggal ini.

Yang tetap berlaku: klip hanya boleh terbit kalau semua gerbang lolos. Kalau satu gerbang gagal, klip tidak terbit dan pemilik dikabari.

## Gerbang wajib sebelum terbit

1. `scripts/check.py` PASS untuk klip dan kampanye terkait.
2. `scripts/postcheck.py` lulus untuk teks yang akan dipublikasikan.
3. Status hak bersih: kampanye resmi atau izin tertulis. Selain itu `TAHAN`, tidak pernah terbit.
4. Tidak ada veto dari `creator-relations` atau `creative-director`.
5. Klip lolos `scripts/gerbang.py` bila perubahan kode menyertainya.

Urutan ini tidak boleh dipotong demi kecepatan. Satu klip yang gagal gerbang lebih murah daripada satu akun kena pembatasan.

## Yang masih manual

- Login dan token platform dibuat pemilik di browsernya. Agen tidak pernah memegang kata sandi akun.
- Persetujuan pembayaran, kampanye berbayar, dan hal yang mengeluarkan uang.
- Mengubah aturan agensi dan berkas terlarang.

## Kalau gagal

Kalau unggah gagal (token kedaluwarsa, batas API, klip ditolak platform), agen berhenti, tidak mengulang berkali-kali, dan mengirim satu laporan ke Telegram berisi penyebab dan langkah berikutnya. Percobaan ulang otomatis maksimal satu kali.

## Kenapa tetap pakai gerbang

Otomatis tanpa gerbang berarti klip jelek, salah hak, atau salah teks bisa terbit tanpa ada yang menahan. Yang membuat akun tumbuh adalah konsistensi dan tidak adanya posting yang memalukan. Gerbang menjaga itu, bukan memperlambat.

## Pemilik

Pemilik (komisaris) memberi izin lisan di obrolan pada 2026-11-25. Aturan ini menggantikan butir keras yang lama.

## Tinjau ulang

Setelah 20 posting otomatis pertama, atau 2026-12-16, mana yang lebih dulu. Yang dinilai: jumlah kegagalan unggah, jumlah klip yang ditahan gerbang, dan apakah ada insiden akun.
