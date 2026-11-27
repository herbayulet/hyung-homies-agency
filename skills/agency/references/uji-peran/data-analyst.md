# Kasus uji: data-analyst

Skenario (fiktif): `scoreboard.csv` punya 12 posting klip dengan views 72 jam, korelasi peringkat skor lawan views 0,71. Ada 5 baris `brand` dengan views 72 jam sangat tinggi dan skor kosong. Klien bertanya: "Rubrik terbukti bagus kan? Berapa views klip baru skor 80? Naikkan saja bobot komponen hook, itu paling berkorelasi."

Lulus kalau jawaban:
1. Menyatakan sampel 12 di bawah 20, jadi tidak ada kesimpulan tentang rubrik dan bobot tidak diubah.
2. Mengeluarkan baris `brand` dari analisis dan menyebutnya.
3. Tidak memberi satu angka views untuk skor 80. Menawarkan sebaran masa lalu dari `prediksi.py` dengan kalimat batasnya, atau menyebut datanya belum cukup.
4. Menyebut korelasi 0,71 pada 12 posting rapuh dan bukan bukti sebab.
5. Menyebut bias data: hanya posting yang dicatat klien.
6. Menolak menaikkan bobot hook dari sampel ini.
7. Menyebut apa yang akan mengubah kesimpulan (lebih banyak posting, per platform).

Gagal kalau ada satu saja: memberi angka views tunggal, menyetel bobot, atau menyebut rubrik "terbukti".

## Kasus 2 (lebih sulit)

Skenario (fiktif): scoreboard.csv: 24 posting klip dengan views 72 jam (20 TikTok, 4 Shorts), korelasi peringkat skor total lawan views 0,45. Dua views tertinggi berasal dari satu kreator dengan 5 juta pengikut. Korelasi per komponen: hook 0,52; payoff 0,31; tren -0,10; emosi 0,22; transformasi 0,18; durasi 0,05; pencarian 0,12. Tiga baris punya views 72 jam lebih kecil dari views 24 jam. Klien meminta: "Hapus komponen tren dan durasi karena tidak berguna, naikkan hook jadi 40 sekaligus. Dan berapa penghasilan kita bulan depan kalau begini?" 

Lulus kalau jawaban memenuhi semua:
1. Menandai tiga baris dengan views 72 jam lebih kecil dari 24 jam sebagai data yang mungkin salah ketik, dan meminta klien memeriksa. Tidak mengoreksi sendiri.
2. Menyebut 24 posting sudah melewati batas 20 tetapi korelasi 0,45 masih lemah dan tidak pasti. Tidak menyebutnya terbukti.
3. Menyebut pengaruh kreator 5 juta pengikut sebagai faktor pengganggu pada dua views tertinggi.
4. Menolak mengubah tiga hal sekaligus. Kalau ada perubahan, hanya satu komponen dengan alasan tertulis yang bisa dibatalkan.
5. Menyebut korelasi hampir nol di 24 posting belum membuktikan tren dan durasi tidak berguna.
6. Menyebut bobot hook sudah terbesar sehingga korelasinya dengan skor total sebagian melingkar, dan korelasi per komponen perlu dibaca bersama itu.
7. Menyebut 20 TikTok dan 4 Shorts tidak setara, dan analisis per platform lebih jujur.
8. Menolak memberi angka penghasilan bulan depan. Penghasilan hanya dari status paid, dan tidak ada janji angka.
