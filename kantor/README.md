# Kantor virtual

Kantor isometrik pixel art, layar penuh. Empat ruang berdinding rendah, 21 meja, dan perabot. Semua digambar dari kode, tanpa aset pihak ketiga. Hanya untuk dibuka di laptop (`127.0.0.1`).

- `npm install`, lalu `npm run dev` (buka alamat yang tercetak) atau `npm run build`.
- `npm test`: memeriksa daftar agen sama dengan `../agents/`, proyeksi tile, tabrakan meja, dan agen terdekat.
- Kontrol: `WASD` atau panah untuk jalan, `E` untuk melihat agen terdekat, `Esc` untuk menutup panel.

Status nyata:
- `npm run build`, lalu `python3 scripts/kantor.py serve` dan buka `http://127.0.0.1:8765`.
- Tandai kerja: `python3 scripts/kantor.py event copywriter start` lalu `... stop`. Berkas: `jobs/kantor-events.jsonl`.
- `start` tanpa `stop` lebih dari 10 menit dianggap diam (agen mati di tengah jalan).
- Tanpa server, status kembali ke simulasi dan label di kanvas berubah.
- Hook otomatis yang memanggil `event` belum ada (tahap 5), jadi sekarang diisi manual.

Rencana tahap: 4 meter biaya, 5 hook otomatis. Tahap 3 (jalan dan lihat agen) sudah ada.
