# Studio drama lokal: ingatan proyek, bukan mesin video

Tanggal: 1 Desember 2026.

## Apa ini

`studio/` adalah aplikasi lokal kecil untuk menjalankan drama AI seperti proyek, bukan seperti obrolan. Isinya: konteks cerita, daftar tokoh, lokasi, gaya, daftar shot, dan status tiap shot. Prompt shot berikutnya lahir dari konteks itu, jadi tidak perlu membaca ulang percakapan atau gambar lama.

Jalankan:

```
python3 -I studio/app.py
```

Buka `http://127.0.0.1:8765`. Data proyek di `jobs/studio/<slug>/`, ikut aturan `jobs/` yang di-gitignore. Uji cepat: `python3 -I studio/app.py --selftest`.

## Yang bisa

- Proyek dengan cerita, tokoh, lokasi, gaya yang tersimpan dan bisa diubah kapan saja.
- Tambah shot, lalu tekan **Buat prompt**. Prompt otomatis memuat hanya tokoh yang disebut di shot itu.
- Salin prompt, generate di Flow, taruh hasilnya `shots/NN.mp4`, tekan **Tandai selesai**.
- **Ambil frame akhir** dari shot selesai, jadi start frame untuk shot berikutnya. Ini yang menjaga kontinuitas tanpa menyimpan gambar manual.
- **Rakit episode**: memanggil `scripts/episode.py` dengan hook dan `--shot-max 5`, plus narasi `voice/maya.mp3` kalau ada.

## Yang tidak bisa

- **Tidak menggenerate video.** Tidak ada model video di dalamnya. Flow tetap manual karena kuota gratisnya tidak punya API, dan Gemini API berbayar sekitar Rp9.000 per shot 8 detik.
- Tidak menulis cerita sendiri. Cerita tetap dari diskusi dengan agen, lalu ditempel ke kolom Cerita.

## Kenapa bukan tiruan Suno

Suno punya model musik sendiri. Yang bisa kita tiru adalah alur kerjanya: satu proyek, satu konteks, hasil terakhir selalu diingat. Mesin videonya tetap milik Google (Flow) atau model open source di GPU sewaan. Aplikasi ini yang menghapus beban mengingat, bukan beban generate.

## Hubungan dengan REA dan Craft Anything

Dua alat itu untuk membedah software lalu membangun ulang versinya. Berguna kalau nanti mau meniru alur UI Suno atau Flow secara detail, tapi tidak menyediakan model video. Untuk sekarang tidak dipakai karena tidak menyentuh hambatan kita, yaitu kuota gratis dan konsistensi shot.
