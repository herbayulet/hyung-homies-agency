# Tabel izin agen

Tiga tingkat, urut `bebas < kabari < izin`. Pola dari ceo-of-agents (MIT), ditulis ulang untuk agensi ini.

| Tingkat | Aturan |
|---|---|
| bebas | Kerjakan dan sebut di laporan |
| kabari | Satu baris sebelum bertindak: apa, di mana, isinya. Tidak menunggu balasan |
| izin | Menunggu persetujuan klien secara eksplisit, diminta sempit dan tepat |

| Aksi | Tingkat |
|---|---|
| baca, cari, analisis | bebas |
| tulis ke `jobs/<id>/agency/` | bebas |
| tulis draf hook, caption, SEO | bebas |
| catat biaya atau views (`biaya.py`, `scoreboard.py`) | bebas |
| unduh video dari daftar yang haknya disetujui | kabari |
| potong klip (`cut.py`) | kabari |
| commit ke repo agensi | kabari |
| unduh video dari kreator tanpa status hak | izin |
| pasang paket sistem, `sudo`, ubah server | izin |
| push cabang `auto/*` repo ini: setelah gerbang, QA, keamanan, dan peninjau lolos, dan pemilik membalas setuju di Telegram untuk item itu | izin (per item, lewat Telegram) |
| merge PR ke `main`, lewat tombol Gabung terpisah di Telegram | izin (per item) |
| push langsung ke `main` (tidak pernah dilakukan agen atau bot), ubah repo menjadi publik, menyentuh repo lain | izin |
| mengubah berkas terlarang di `alur-perubahan-kode.md` | izin |
| posting ke platform apa pun | izin |
| menghubungi orang di luar (kreator, platform) | izin |
| mengeluarkan uang, langganan, iklan berbayar | izin |
| memutar atau mencabut kunci dan token | izin |
| menghapus data atau repo | izin |
| mengubah aturan agensi atau tabel ini | izin |

Aturan keras di `aturan-agensi.md` menang atas tabel ini.

## Catatan keputusan

Setiap keputusan penting ditulis sebagai berkas baru `keputusan/YYYY-MM-DD-<slug>.md`, tidak menimpa yang lama. Isi: keputusan, alasan satu kalimat, pemilik, tanggal tinjau. `ceo` menulisnya setelah rapat.
