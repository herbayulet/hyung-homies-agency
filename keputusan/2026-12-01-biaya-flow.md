# Keputusan: batas biaya Google Flow

Tanggal: 1 Desember 2026. Pemilik: komisaris. Dijalankan: CEO.

## Keputusan

Batas biaya produksi drama AI: **Rp15.000 per hari**. Sampai episode 1 tayang, produksi memakai **kredit gratis saja (Rp0)**. Langganan dibeli hanya setelah ada angka retensi, dan urutannya Plus dulu, bukan Pro. Ultra tidak dipakai sama sekali.

## Harga dan kredit yang dipakai

Angka kredit dari halaman bantuan Google Flow, harga dari halaman paket Google Indonesia, dicek 1 Desember 2026 lewat pencarian web. Bukan dari API resmi, jadi bisa berubah.

| Paket | Harga | Kredit Flow | Per hari |
|---|---|---|---|
| Gratis | Rp0 | 50 per hari | Rp0 |
| Google AI Plus | Rp75.000/bulan | 50/hari + 200/bulan | Rp2.500 |
| Google AI Pro | Rp309.000/bulan | 50/hari + 1.000/bulan | Rp10.300 |
| Ultra 5x | Rp1.579.000/bulan | 50/hari + 10.000/bulan | Rp52.600 |

Model: **Veo 3.1 Lite 720p, 10 kredit per klip** 4, 6, atau 8 detik. Satu episode 11 shot = 110 kredit, realistis 130 sampai 150 dengan retry.

Mulai 5 Desember 2026 Veo 3.1 Fast, Veo 3.1 Quality, dan Omni Flash 1.1 pensiun dari Flow. Yang tersisa Omni Flash 1.2 (3 kredit per detik 720p, jadi 15 kredit untuk 5 detik) dan Veo 3.1 Lite (tetap 10 kredit per klip). **Lite tetap yang termurah**, jangan pindah ke Omni untuk shot biasa.

## Hitungan terhadap batas

- Satu episode 11 shot setiap hari = 110 kredit/hari = 3.300 kredit/bulan. Pro hanya memberi 2.500. Tidak muat, bahkan sebelum retry.
- Satu episode per 2 hari = sekitar 55 kredit/hari = 1.650 kredit/bulan. Muat di Plus (1.700), dan muat dengan sisa di Pro.
- Episode 7 sampai 8 shot setiap hari = 2.100 sampai 2.400 kredit/bulan. Muat di Pro, masih di bawah Rp15.000/hari.

Jadi dengan Rp15.000/hari, pilihannya dua: **satu episode per 2 hari** (Plus, Rp2.500/hari) atau **satu episode pendek setiap hari** (Pro, Rp10.300/hari). Tidak ada paket yang memberi episode 11 shot setiap hari di bawah batas.

## Pemicu naik paket

1. Gratis: sampai episode 1 dan 2 tayang. Biaya nol.
2. Plus Rp75.000: dibeli kalau produksi terbukti jalan dan median views 7 hari di atas 3.000 (sama dengan tingkat "sedang" di `docs/catatan/BATAS-BIAYA-TOKEN.md`).
3. Pro Rp309.000: hanya kalau Plus terbukti kurang, yaitu antrean shot tertahan lebih dari 3 hari berturut-turut sambil angka views tetap di atas 3.000.
4. Ultra: ditolak. Rp52.600/hari lebih dari tiga kali batas.

## Konsekuensi yang harus diterima

1. Satu episode butuh 2 sampai 3 hari dengan kredit gratis, karena 50 kredit/hari hanya 5 shot.
2. Kredit harian hangus kalau tidak dipakai, dan tidak menumpuk.
3. Di jam sibuk (21.00 sampai 24.00 WIB) akun gratis bisa diblokir generasi. Kerjakan siang atau sore.
4. Retry memakan kredit. Tiga retry per episode menambah sekitar 30 kredit, jadi jangan prompt asal.
5. Harga dan aturan kredit bisa berubah kapan saja. Angka di dokumen ini berlaku sampai ada pengecekan baru.
