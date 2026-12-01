# Drama AI untuk Facebook: karakter, naskah, dan mesin produksi

Tanggal: 30 November 2026. Catatan: pencarian web gagal hari ini, jadi angka pasar di bawah ini bertanda "belum terverifikasi" kalau bukan dari data yang kita baca sendiri.

## Yang kita sudah tahu dari data, bukan dugaan

Dari kanal `UfaLyaa_Ch` yang kita amati kemarin:

| Jenis | Views |
|---|---|
| Adegan karakter pendek, 10 detik | 380 ribu sampai 1,4 juta |
| Serial bersambung, Part 01 dan 02 | 29 ribu dan 43 ribu |

Kesimpulan yang berlaku juga di Facebook: **karakter dulu, alur kemudian.** Orang menonton karena mengenal orangnya, bukan karena penasaran plotnya.

## Kenapa Facebook berbeda dari YouTube Shorts

Ini yang mengubah desain produk:

| Hal | YouTube Shorts | Facebook Reels |
|---|---|---|
| Panjang ideal | 10 sampai 20 detik | 30 sampai 60 detik |
| Penonton | lebih muda, cepat bosan | lebih tua, sabar, suka cerita |
| Bahasa Inggris | US, UK, Kanada | Filipina, Nigeria, India, Kenya, Pakistan, ditambah US/UK usia 45+ |
| Sinyal distribusi | retensi 3 detik | retensi 3 detik plus share dan komentar |
| Monetisasi | YPP, 1.000 subs plus 10 juta views | undangan Content Monetization, tidak bisa dikejar sendiri |

Artinya: di Facebook, **sinetron bersambung justru masuk akal**, dan 45 sampai 60 detik adalah panjang yang wajar. Ini kebalikan dari YouTube Shorts yang memaksa 10 detik.

Tapi ada satu konsekuensi yang harus diterima: penonton Facebook berbahasa Inggris kebanyakan dari Asia Selatan dan Afrika. Volumenya besar, bayaran per view rendah. Kalau targetnya US/UK murni, itu penonton 45 tahun ke atas, dan saingannya kanal drama yang sudah mapan.

## Karakter yang saya pilih

Satu keluarga, satu rumah, empat orang. Alasan: bisa dimainkan semua kalangan, konfliknya tidak habis, dan hanya butuh dua lokasi.

| Karakter | Usia | Peran | Fungsi |
|---|---|---|---|
| Rosa | 62 | nenek, kepala keluarga | sumber aturan dan rahasia |
| Maya | 34 | anak perempuan, pulang setelah bercerai | tokoh yang kita bela |
| Ethan | 8 | anak Maya | pemancing simpati dan share |
| Ray | 38 | anak laki-laki Rosa, ambisius | sumber konflik |

Nama dipilih netral supaya bisa dipakai di banyak negara berbahasa Inggris. Kalau nanti terbukti pasar Indonesia lebih besar, tinggal diganti tanpa mengubah struktur.

## Kenapa struktur ini bisa diskalakan sampai 60 hari

Mesinnya bukan cerita panjang, tapi **konflik tunggal per episode**. Setiap episode satu konflik, satu pengungkapan kecil, satu penggantung.

Dua belas jenis konflik yang bisa diulang dengan urutan berbeda:

1. Warisan yang tidak dibagi adil
2. Tuduhan mencuri yang salah alamat
3. Mantan suami muncul lagi
4. Anak yang dianggap pembohong
5. Rahasia Rosa yang terbongkar sedikit
6. Ray butuh uang, caranya kotor
7. Tetangga yang ikut campur
8. Maya dituduh gagal mendidik Ethan
9. Ulang tahun yang jadi ajang perbandingan
10. Surat wasiat yang hilang
11. Orang asing yang mengaku keluarga
12. Rumah yang hampir dijual

Dua belas konflik dikali empat karakter, dengan urutan berbeda, menghasilkan lebih dari cukup episode untuk 60 hari tanpa terasa mengulang.

## Musim pertama, 12 episode

| Ep | Konflik | Penggantung |
|---|---|---|
| 1 | Maya pulang tanpa uang, Ray mengejek | Rosa menutup pintu di depan Ray |
| 2 | Ethan dituduh mencuri jam | jam itu ada di saku Ray |
| 3 | Mantan suami datang minta maaf | Maya menolak, Rosa justru menyambutnya |
| 4 | Rosa pingsan | surat wasiat hilang dari laci |
| 5 | Ray memaksa jual rumah | Maya menemukan nama pemilik sebenarnya |
| 6 | Tetangga menyebar gosip | Ethan mendengar kebenaran |
| 7 | Ulang tahun Rosa | Ray mengumumkan hal yang tidak seharusnya |
| 8 | Maya hendak pergi | Rosa menyebut satu nama yang mengubah segalanya |
| 9 | Orang asing mengaku keluarga | Rosa mengenalinya |
| 10 | Ray kehabisan cara | Maya menawarkan syarat |
| 11 | Keputusan Rosa | Ray membocorkan rahasia terakhir |
| 12 | Rumah dan nama | Pintu terbuka untuk musim kedua |

## Hook: aturan yang tidak boleh dilanggar

Tiga detik pertama menentukan. Untuk drama di Facebook, rumus yang bekerja:

1. **Kalimat tuduhan.** "You stole from your own grandmother."
2. **Kalimat pertanyaan.** "Who is this woman my father left everything to?"
3. **Kalimat ancaman.** "By Friday, this house is mine."
4. **Kalimat pengungkapan.** "She's not your sister."
5. **Kalimat angka.** "Three days to pay, or we lose the house."
6. **Kalimat anak.** "Grandma, why does Uncle Ray hate us?"

Aturan: hook harus dibayar di episode itu juga, jangan menggantung tanpa jawaban. Penggantung dipakai di **akhir**, bukan di awal. Hook palsu menaikkan retensi 3 detik lalu membunuh retensi 10 detik, dan itu lebih buruk daripada tidak ada hook.

## Gaya produksi yang realistis

Video AI penuh untuk orang berbicara masih terlihat aneh: mulut tidak sinkron, tangan berubah, wajah meluncur. Untuk 45 detik drama, itu terlalu berisiko.

Yang saya sarankan: **panel bergerak**.

- 8 sampai 10 gambar AI per episode, wajah konsisten dari satu gambar referensi.
- Gerak halus: zoom lambat, geser sedikit. Bukan animasi penuh.
- Sulih suara per karakter dengan `edge-tts`, satu suara tetap per orang.
- Caption per kata dari `cut.py`, musik bebas royalti atau tanpa musik dulu.
- Hasilnya terasa seperti komik bersuara, bukan video murahan.

Alasannya: gambar yang konsisten jauh lebih mudah daripada video yang konsisten, dan biayanya nol selama model gambar gratis dipakai.

## Halaman Facebook

Acuan: halaman `Rosalia Moreti` (56K followers, kategori `Digital creator`, bio `Creating cinematic stories with Ai` plus tautan `stan.store`). Yang ditiru bentuknya, bukan isinya.

Isi yang dipakai:

| Bagian | Isi |
|---|---|
| Nama halaman | `Maya Reyes` |
| Kategori | `Digital creator`, tambahan `Entertainment` |
| Bio | `Family drama. One house. One inheritance. Made with Ai.` |
| Foto profil | wajah Maya, potongan dekat, 320x320, dipotong lingkaran |
| Sampul | rumah keluarga tua dari depan, cahaya jendela hangat, tanpa teks, 851x315 |

Kenapa nama orang: acuan itu tumbuh karena orang mengikuti orang bernama, bukan nama brand. Kenapa `Reyes`: netral, masuk di Filipina, Meksiko, dan negara berbahasa Inggris. Kalau nanti datanya bilang pasar lain lebih besar, nama belakang bisa diganti tanpa mengubah cerita.

Kenapa beda dari acuan: acuan itu perempuan muda glamor di vila dan restoran mewah. Kita perempuan 34 tahun yang pulang tanpa uang ke rumah tua. Bedanya kelas sosial dan tempat, bukan genre, karena genre drama keluarga memang yang bekerja.

### Soal uang, jangan salah kira

Halaman acuan tidak membuktikan undangan Content Monetization. Yang terlihat di bio adalah tautan `stan.store`, yaitu produk digital atau affiliate. Untuk kita yang semua biayanya harus nol, tautan itu jalur uang yang lebih realistis daripada menunggu undangan Meta.

Aset tipografi tanpa wajah masih bisa dipakai sebagai penanda sementara: `python3 brand/make_assets_rosa.py`. Begitu wajah Maya dibuat di AI Studio, foto profil diganti wajah, dan nama berkas disesuaikan.

Jangan memakai kata AI di nama halaman. Acuan itu pun menaruh "Ai" di bio, bukan di nama. Penandaan konten sintetis tetap wajib untuk video realistis, di pengaturan dan deskripsi.

## Masalah: panel bergerak kena larangan format monetisasi

Dicek 1 Desember 2026 di Meta Content Monetization Policies dan Meta Business Help. Format berikut **tidak bisa dimonetisasi**:

| Format terlarang | Bunyi aturan Meta | Kena ke rencana kita? |
|---|---|---|
| Static videos | "one static image and little to no motion" | ya, kalau satu panel ditahan lama |
| Slideshows of images | "primarily displays static images played in succession" | ya, ini persis 8 sampai 10 panel berurutan |
| Text montages | "still or moving images with overlaid text" | ya, kalau caption menutupi sebagian besar bingkai |

Artinya rencana "panel bergerak" di atas masih bisa jalan untuk **pertumbuhan penonton**, tapi kemungkinan besar **tidak menghasilkan uang** di Facebook. Ini harus diputuskan sebelum 60 episode dibuat, bukan setelah.

Tiga jalan yang masih terbuka:

1. **Gerak nyata per panel.** Model gambar-ke-video menghasilkan 3 sampai 5 detik gerak per panel, disambung jadi 45 detik. Lebih mahal dan lebih lambat, tapi bukan slideshow.
2. **Rekam sebagian nyata.** Satu orang dewasa membaca dialog di depan kamera, panel AI dipakai sebagai b-roll. Ini juga lolos syarat "langsung menampilkan pembuatnya".
3. **Terima tanpa monetisasi.** Page jalan untuk membangun penonton dan menjual hal lain, uang bukan dari Meta. Jujur, tapi mengubah seluruh alasan proyek ini ada.

## Yang masih belum terverifikasi

- Penonton Facebook per negara: belum ada angka dari sumber primer.
- Apakah Content Monetization benar-benar menerima kanal drama AI. Programnya undangan, tidak ada ambang angka resmi, jadi tidak ada yang bisa dikejar.
- Retensi 3 detik yang realistis untuk drama 45 detik di Facebook.

## Yang sudah terverifikasi hari ini

- Content Monetization: **undangan saja**, tidak ada ambang pengikut resmi. Reels minimum 10 detik, watch time di bawah 5 detik tidak dihitung.
- Penandaan AI: wajib untuk video dan suara yang realistis, **tidak wajib** untuk gambar. Meta bisa menambahkan label "AI Info" sendiri dari metadata.
- Format terlarang: static video, slideshow gambar, looping, text montage, iklan tertanam.
- Ukuran sampul Halaman 851x315 (minimum 400x150), foto profil 320x320 dipotong lingkaran.

Angka penonton Facebook per negara tetap belum ada. Yang soal penerimaan kanal drama AI sudah terjawab sebagian: tidak ada larangan AI secara eksplisit di kebijakan monetisasi, tapi format slideshow gambar dilarang, dan uang tetap lewat undangan.
