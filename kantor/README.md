# Kantor virtual

Tampilan kantor 21 agen. Tahap 1: simulasi acak. Tahap 2: status kerja nyata dari berkas kejadian; tanpa server, tampilan kembali ke simulasi dan labelnya berubah. Hanya untuk dibuka di laptop (`127.0.0.1`).

- `npm install`, lalu `npm run dev` (buka alamat yang tercetak) atau `npm run build`.
- `npm test`: memeriksa daftar agen sama dengan `../agents/` dan logika gerak CEO.
- `?t=14` di alamat memulai simulasi dari detik ke-14 (adegan CEO lapor), untuk pengujian.

Status nyata (tahap 2):
- `npm run build`, lalu `python3 scripts/kantor.py serve` dan buka `http://127.0.0.1:8765`.
- Tandai kerja: `python3 scripts/kantor.py event copywriter start` lalu `... stop`. Berkas: `jobs/kantor-events.jsonl`.
- `start` tanpa `stop` lebih dari 10 menit dianggap diam (agen mati di tengah jalan).
- Hook otomatis yang memanggil `event` belum ada (tahap 5), jadi sekarang diisi manual.

Rencana tahap: 3 gerak dan tombol persetujuan, 4 meter biaya, 5 hook otomatis.
