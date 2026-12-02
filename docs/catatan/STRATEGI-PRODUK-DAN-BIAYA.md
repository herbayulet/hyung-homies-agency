# Strategi produk dan sumber pendapatan Lontar

Tanggal: 3 Desember 2026. Status: draf keputusan, belum dijalankan.

## Posisi

Lontar bukan pesaing langsung graphify, beans-memory, atau supermemory. Ketiganya bekerja di lapisan ingatan atau graf. Lontar bekerja di lapisan kontrol: apa yang harus selesai, apa buktinya, dan skill mana yang membaik.

Kalimat posisi yang boleh dipakai:

> Lontar is the local control plane that remembers your project, verifies that tasks actually finished, and trains a skill with numbers.

Kalimat yang tidak boleh dipakai: "lebih hebat dari X", selama arena belum dijalankan.

## Model bisnis: open core

- Inti tetap MIT dan jalan penuh di laptop. Ini yang membuat orang percaya.
- Yang dijual adalah kenyamanan, bukan kode: server, sinkronisasi, antarmuka jarak jauh, dan tenaga komputasi untuk latihan skill.
- Jangan memotong fitur lokal untuk memaksa bayar. Reputasi lebih mahal daripada satu langganan.

## Tiga tingkat

| | Gratis (MIT) | Pro | Tim |
|---|---|---|---|
| Harga usulan | Rp0 | Rp99.000/bulan atau $6 | Rp249.000/kursi/bulan atau $15 |
| Semua fitur lokal | ya | ya | ya |
| Endpoint MCP publik (HTTPS) | tidak | ya, 1 workspace | ya, 5 workspace |
| Sinkronisasi antar perangkat | tidak | terenkripsi, 1 pengguna | ya |
| Riwayat dan cadangan | manual | 30 hari | 1 tahun |
| Audit tugas dan pemeriksa | lokal | lokal | log terpusat, peran |
| Webhook dan laporan mingguan | tidak | ya | ya |
| Latihan skill hosted | bayar per paket | 20 run/bulan | 100 run/bulan |
| Dukungan | komunitas | email | prioritas |

Tambahan berbayar terpisah:
- Paket latihan skill: Rp49.000 per 50 run, untuk yang ingin coach jalan di server tanpa laptop menyala.
- Katalog skill terkurasi dengan pemeriksaan keamanan, bagi hasil 70/30 untuk penulis.

## Kenapa orang mau bayar

1. **ChatGPT web dan asisten ponsel tidak bisa membaca folder lokal.** Endpoint MCP publik menutup celah itu. Ini nilai jual paling kuat, bukan ingatan.
2. **Laptop tidak selalu menyala.** Sinkronisasi dan latihan hosted menjawab itu.
3. **Tim butuh bukti.** Log pemeriksa dan peran reviewer lebih mudah dijual ke manajer daripada ke individu.

## Hitungan biaya

| Pos | Perkiraan |
|---|---|
| VPS 2 vCPU, 4 GB | Rp105.000/bulan |
| Domain | Rp150.000/tahun |
| Penyimpanan cadangan 50 GB | Rp30.000/bulan |
| Gateway pembayaran | 2,9 persen sampai 4,4 persen per transaksi |
| Token untuk latihan hosted | Rp6.000 per run 10 tugas x 2 iterasi |
| Total tetap | sekitar Rp150.000/bulan |

Titik balik modal: dua pelanggan Pro. Realistisnya butuh 10 pelanggan Pro untuk menutup biaya plus waktu.

## Urutan membangun

1. **Endpoint MCP publik dengan token dan enkripsi at rest.** Ini satu-satunya fitur yang tidak bisa ditiru dengan mudah dan langsung menyelesaikan batas ChatGPT web.
2. **Sinkronisasi blob terenkripsi.** Cukup satu bucket, bukan database terpusat.
3. **Pembayaran dan pembatasan kuota.** Stripe atau Xendit, satu halaman harga.
4. **Latihan skill hosted** dengan dashboard hasil.
5. **Katalog skill** setelah ada 20 pengguna aktif.

## Risiko

- Menjanjikan privasi lalu menyimpan data di server adalah kontradiksi. Kalau sinkronisasi dibuat, harus terenkripsi ujung ke ujung dan dijelaskan apa yang terlihat oleh server.
- MIT berarti orang lain boleh menjalankan versi hosted sendiri. Pertahanannya nama, kepercayaan, dan kenyamanan, bukan lisensi.
- Pasar alat agen sedang ramai. Tanpa peluncuran yang rapi, produk sebaik apa pun tidak terlihat.
- Jangan menagih sebelum ada 100 pengguna gratis yang benar-benar memakai. Langganan pertama dari orang yang tidak memakai akan berhenti bulan kedua.

## Rem

- Tidak ada iklan berbayar sebelum pendapatan pertama.
- Tidak ada server sebelum 50 pengguna aktif mingguan.
- Harga tidak naik sebelum ada dua fitur Pro yang dipakai.
