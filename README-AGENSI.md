# hyung-homies-agency

Plugin Claude Code dan OpenCode untuk menjalankan agensi kecil yang mencari momen menarik dari konten GTA VI berbahasa Inggris, memotongnya jadi klip vertikal, menulis hook dan caption, lalu menyiapkan paket posting. Manusia menyetujui setiap posting.

Status: pengembangan. Belum ada alur yang teruji di video asli (`ffmpeg` belum dipasang di mesin pengembang). Tidak ada klaim penghasilan.

## Isi

- `agents/`: 17 peran (4 direktur, 2 tech, 11 operasional). Format Claude Code, akan dikonversi untuk OpenCode.
- `skills/agency`: urutan kerja semua peran. `skills/rapat`: rapat pagi, mingguan, per bagian. `skills/post-pack`: hook, caption, SEO, skor.
- `scripts/postcheck.py`: pemeriksa tulisan (tanda pisah panjang, kata kosong AI, klaim terlarang). `biaya.py`: buku biaya dan batas harian. `scoreboard.py`: catatan views.
- `scripts/moments.py --mood funny|awkward|thriller`: pencari momen dengan tag mood berbasis kata kunci (bahasa Inggris).
- `docs/catatan/`: hasil review keamanan, evaluasi, dan rencana server dan OpenCode.

## Aturan keras

Tidak ada upload otomatis. Klip hanya dari kreator dengan kampanye resmi atau izin tertulis. Kredit kreator ada di caption. Tabel izin ada di `skills/agency/references/tabel-izin.md`.

## Pakai

```
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python3 scripts/postcheck.py --selftest
```

Jangan menjalankan `pip install` atau skrip pada video sebelum membaca `docs/catatan/REVIEW.md`. Isi `biaya.csv`, `scoreboard.csv`, dan berkas `.env` tidak masuk repo (lihat `.gitignore`).

Atribusi: lihat `NOTICE.md`.
