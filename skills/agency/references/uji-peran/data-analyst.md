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
