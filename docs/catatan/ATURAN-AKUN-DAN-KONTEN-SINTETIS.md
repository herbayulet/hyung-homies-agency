# Aturan akun, otomatisasi, dan konten sintetis

Tanggal: 30 November 2026. Dokumen ini menjawab satu hal: siapa yang membuat akun, siapa yang mengunggah, dan apa yang boleh disembunyikan dari platform. Jawaban singkatnya: akun milik pemilik, unggahan lewat API resmi, dan tidak ada yang perlu disembunyikan karena yang kita kerjakan memang bukan konten sintetis.

## Siapa membuat akun

Pemilik. Selalu.

- YouTube, Facebook, TikTok, Instagram mewajibkan verifikasi identitas dan nomor telepon. Itu tidak bisa diwakilkan, dan memang tidak seharusnya.
- Pemilik juga yang menyetujui izin OAuth. Di layar persetujuan itu tertulis nama app dan izinnya. Itu hak pemilik, bukan agen.
- Agen tidak pernah meminta kata sandi, tidak pernah menyimpan kata sandi, dan tidak bisa membuat akun.

## Siapa yang mengunggah

Agen, lewat API resmi, memakai token yang pemilik berikan dan bisa dicabut kapan saja.

Ini penting dipahami: unggahan lewat API resmi **bukan** sesuatu yang perlu disembunyikan. Platform tahu, karena API itu milik mereka. Yang mereka larang adalah cara curang, bukan alat resmi. Tools pihak ketiga untuk penjadwalan melakukan hal yang sama.

## Apa yang memang tidak boleh

Daftar ini bukan soal selera, ini soal akun hilang:

1. **Menyamar sebagai manusia tertentu.** Membuat persona palsu dengan nama, wajah, dan riwayat hidup karangan. Melanggar ketentuan identitas di semua platform.
2. **Menyembunyikan konten sintetis yang realistis.** YouTube, TikTok, dan Meta mewajibkan penandaan saat gambar, suara, atau video dibuat atau diubah AI sehingga terlihat nyata. Tidak menandai berisiko teguran, penghapusan, atau pembekuan.
3. **Konten massal dan repetitif.** Kebijakan YouTube soal konten tidak autentik menyasar video yang diproduksi massal tanpa nilai tambah. Ini yang mematikan kanal AI, bukan labelnya.
4. **Memanipulasi engagement.** Beli views, tukar like, akun cadangan untuk melipatgandakan payout kampanye. Ini pelanggaran kampanye dan platform sekaligus.
5. **Menyiasati pembatasan akun.** Ganti IP, akun baru, atau perangkat untuk menghindari hukuman. Akibatnya permanen: seluruh akun terkait ikut kena.
6. **Memakai lagu, suara, atau wajah orang tanpa hak.** Termasuk suara streamer yang ditiru AI.

## Apa yang boleh, dan justru membuat akun terlihat dikelola manusia

1. Menulis caption sendiri, bukan template yang sama di setiap posting.
2. Memilih momen dengan penilaian, bukan memotong semua yang bergerak.
3. Jam unggah bervariasi, tidak menit yang sama setiap hari.
4. Membalas komentar dengan tangan manusia, bukan model otomatis.
5. Tidak menempel watermark "made with AI" pada video yang memang bukan buatan AI.
6. Menyebut sumber dan streamer yang diklip, karena itu memang aturan kampanye.

## Kenapa pipeline kita tidak perlu penandaan

Klip GTA VI kita adalah potongan video asli dari streamer asli, dipotong, diberi caption, dan hook. Tidak ada wajah palsu, tidak ada suara palsu, tidak ada adegan yang dibuat dari nol. Itu editing, bukan konten sintetis.

Penandaan baru wajib kalau nanti kita membuat:

- kanal anak-anak dengan animasi buatan AI,
- drama AI dengan karakter dan suara buatan,
- sulih suara yang meniru suara orang.

Untuk tiga itu, penandaan adalah syarat, bukan pilihan. Kalau ditutupi, yang hilang bukan cuma video, tapi akun.

## Kesimpulan operasional

Yang membuat akun aman bukan menghindari deteksi, tapi tidak punya alasan untuk dideteksi. Otomatisasi resmi, konten asli yang diedit, caption yang ditulis, dan penandaan saat memang perlu. Itu strategi yang tahan lama. Menyamar sebagai manusia adalah strategi yang menang hari ini dan hilang bulan depan.
