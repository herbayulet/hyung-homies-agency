# Langkah Facebook dan Instagram, dari nol sampai token

Tanggal: 2026-11-25. Semua gratis. Kamu mengerjakan kliknya, saya memakai hasilnya.

## Yang perlu kamu tahu dulu

API Facebook hanya bisa memposting ke **Page**, bukan ke profil pribadi. Profil dengan mode profesional tidak punya API publikasi. Jadi walau profilmu sudah 1.000 pengikut, untuk otomatisasi tetap butuh Page. Pengikut profil tidak pindah otomatis, tapi Page bisa mulai dari nol tanpa masalah.

Instagram juga harus akun profesional dan **tertaut ke Page itu**. Tanpa tautan, analitik dan posting Reels lewat API tidak jalan.

## Langkah 1: siapkan Page (5 menit)

1. Buka `facebook.com/pages/create`.
2. Nama: `Hyung Homies` atau nama agensi pilihanmu. Kategori: Video creator atau Gaming video creator.
3. Setelah jadi, buka Page, Settings, lalu tautkan Instagram: Accounts linked, Connect account.
4. Pastikan Instagram sudah diubah ke akun profesional (Creator) di aplikasi IG, Settings, Account type.

## Langkah 2: buat app di Meta (10 menit)

1. Buka `developers.facebook.com`, login dengan akun yang sama.
2. My Apps, Create App, pilih tipe Business.
3. Di dashboard app, tambahkan produk **Instagram** (Instagram Graph API).
4. Buka Tools, Graph API Explorer.
5. Pilih app-mu di kanan atas, lalu tambahkan izin ini di kolom permissions:
   - `pages_show_list`
   - `pages_read_engagement`
   - `pages_manage_posts`
   - `read_insights`
   - `instagram_basic`
   - `instagram_manage_insights`
   - `instagram_content_publish`
   - `business_management`
6. Klik Generate Access Token. Akan muncul jendela izin. Pilih Page-mu dan akun IG-mu, lalu Allow.

## Langkah 3: ambil token panjang dan simpan sendiri

Jangan pernah menempel token di obrolan, termasuk ke saya. Simpan langsung ke berkas.

```bash
mkdir -p ~/.config/hyung-homies
printf 'META_PAGE_ID=\nMETA_PAGE_TOKEN=\nMETA_IG_ID=\n' > ~/.config/hyung-homies/meta.env
chmod 600 ~/.config/hyung-homies/meta.env
```

Lalu:

1. Token pendek dari Graph API Explorer tukar ke long-lived lewat tombol "Extend Access Token" di halaman yang sama, atau endpoint `oauth/access_token?grant_type=fb_exchange_token`.
2. Ambil Page token: buka Graph API Explorer, jalankan `GET /me/accounts`. Salin `id` Page dan `access_token` Page.
3. Isi berkas tadi: `META_PAGE_ID`, `META_PAGE_TOKEN`, lalu `META_IG_ID` dari `GET /{page-id}?fields=instagram_business_account`.
4. Cek cepat tanpa membocorkan isi berkas:

```bash
set -a; . ~/.config/hyung-homies/meta.env; set +a
curl -s "https://graph.facebook.com/v26.0/$META_PAGE_ID?fields=name,followers_count&access_token=$META_PAGE_TOKEN"
```

Kalau keluar nama Page dan jumlah pengikut, berarti sudah benar. Kalau keluar error `190`, token salah atau kedaluwarsa. Kalau error `200`, izin kurang.

## Masa berlaku

- Page token yang berasal dari long-lived user token tidak kedaluwarsa sendiri, tapi batal kalau kamu ganti kata sandi Facebook atau mencabut akses app.
- Token Instagram long-lived berlaku 60 hari dan harus disegarkan.
- Kalau token dicabut, cukup ulangi Langkah 3. Tidak perlu buat app baru.

## Setelah berkas itu ada

Saya mengerjakan:

1. `scripts/meta_analytics.py`: tarik views, reach, dan retensi Reels, lalu isi `scoreboard.csv`.
2. Verifikasi bahwa unggah Reels ke Page bisa, dengan satu video uji yang tidak dipublikasikan (draft).
3. Laporan harian lewat bot Telegram yang sudah jalan.

Aku tidak pernah meminta kata sandi. Token hanya dibaca dari berkas di luar repo, dan `gerbang.py` menolak commit yang memuat pola token.

## Urutan setelah Facebook

1. YouTube: paling mudah, 30 menit, untuk Shorts dan analitik retensi per detik.
2. Instagram: ikut menempel di Page yang sama, jadi setelah Facebook selesai ini hampir gratis.
3. TikTok: paling lambat, butuh formulir dan review. Jangan tunggu ini untuk mulai.
