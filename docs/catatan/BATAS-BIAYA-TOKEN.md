# Batas biaya token: angka, alasan, dan rem otomatis

Tanggal: 30 November 2026. Pemilik belum menetapkan angka. Dokumen ini menetapkan batas sementara atas nama CEO, dengan alasan yang bisa dibantah, dan rem yang menghentikan sendiri kalau hasilnya buruk.

## Apa yang tercatat hari ini

Dari basis data OpenCode, seluruh pemakaian sampai hari ini:

| Angka | Nilai |
|---|---|
| Giliran assistant tercatat | 1.775 |
| Token input terkumpul | 8,1 juta |
| Sesi ini | 226 ribu input, 31 ribu output, 26 ribu reasoning, 4,8 juta cache read |
| Biaya yang tercatat | $0 |

Biaya tercatat nol karena model yang dipakai berjalan di jalur gratis. Itu bukan berarti pemakaian kita nol, dan bukan jaminan besok masih gratis. Kalau jalur gratis ditutup, angka di atas menjadi dasar hitungan.

## Kenapa token bukan penghambat utama

Pada tarif kampanye $1 per 1K views dan potongan platform 10 persen, satu klip 20 ribu views membayar sekitar $18. Biaya token untuk memilih momen dan menulis hook satu klip berada jauh di bawah satu dolar. Bahkan kalau naik sepuluh kali lipat, satu klip rata-rata sudah menutupnya.

Yang mahal bukan token. Yang mahal adalah klip yang tidak menghasilkan views, karena waktu produksi dan kesempatan kampanye ikut hangus.

## Tiga tingkat, dengan pemicu yang jelas

Batas naik hanya kalau tingkat sebelumnya membayar dirinya sendiri di bulan yang sama.

| Tingkat | Pemicu (median views per klip, 7 hari) | Produksi | Batas token | Model |
|---|---|---|---|---|
| Jelek | di bawah 3.000 | 1 klip per 2 hari | 10 giliran per hari, tanpa model berbayar | gratis saja |
| Sedang | 3.000 sampai 30.000 | 1 sampai 2 klip per hari | 30 giliran per hari, atau sekitar $2 per hari | flash berbayar untuk hook saja |
| Bagus | di atas 30.000 | 3 sampai 5 klip per hari | 60 giliran per hari, atau sekitar $5 per hari | model lebih kuat untuk pilih momen dan hook |

Alasan tiap baris:

- **Jelek**: kalau hook tidak menahan penonton, model yang lebih pintar tidak akan memperbaikinya. Yang dibutuhkan sampel dan perubahan format, bukan token. Menambah biaya di sini hanya mempercepat pemborosan.
- **Sedang**: ada tanda hook mulai bekerja. Token dipakai di tempat yang paling berpengaruh, yaitu kalimat pembuka, bukan di seluruh proses.
- **Bagus**: pemilihan momen jadi penentu karena jumlah produksi naik. Di sini model yang lebih kuat membayar dirinya sendiri lewat hit rate.

## Rem otomatis yang saya pasang

1. Median 7 hari di bawah 1.000 views per klip: produksi turun ke 1 klip per 2 hari dan laporan harian menandai "format perlu diubah".
2. Dua minggu berturut-turut di bawah 1.000: produksi berhenti, bukan jalan lambat. Yang dikirim ke pemilik adalah satu analisis, bukan klip baru.
3. Tidak ada tingkat yang naik otomatis. Kenaikan butuh satu keputusan tertulis, karena yang naik adalah biaya nyata.

## Yang harus diputuskan pemilik nanti

Angka dolar per hari untuk tingkat sedang dan bagus. Sampai itu ada, tingkat jelek berlaku, dan biayanya nol.
