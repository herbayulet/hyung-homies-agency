---
name: rapat
description: Menjalankan rapat agensi (pagi, mingguan, per bagian) dengan CEO, CMO, CTO, CFO dan kepala divisi. Pakai saat user minta rapat, evaluasi mingguan, atau saat agensi harus memutuskan arah.
---

# Rapat

Subagen tidak bisa memanggil subagen lain dan tidak bisa saling bicara. Rapat berjalan lewat kamu (pemanggil) dan berkas, bukan lewat obrolan antar agen.

## Jenis rapat

| Rapat | Peserta | Agenda | Kapan |
|---|---|---|---|
| Pagi | `cfo`, `cmo`, `cto`, lalu `ceo` | biaya kemarin, hasil, blokir, pemicu bangun hari ini | sekali sehari |
| Mingguan | semua direktur + `account-director`, `data-analyst` | angka 72 jam, lajur, prioritas, biaya | sekali seminggu |
| Per bagian | kepala bagian + anggotanya | satu masalah, satu keputusan | saat ada blokir |

## Langkah

1. Siapkan `jobs/<id>/agency/rapat/<tanggal>-<jenis>/` dan tulis `agenda.md` (maksimal 5 butir, dari `status.md` dan `scoreboard.csv`).
2. Panggil peserta paralel dalam satu pesan, kecuali `ceo`. Tiap peserta menulis `<peran>.md` (maksimal 15 baris) dan membalas satu kalimat.
3. Baca semua berkas masukan. Cari tiga hal: setuju, bertentangan, dan butuh keputusan klien.
4. Panggil `ceo` sendirian dengan path folder rapat. Dia menulis `keputusan-ceo.md`.
5. Tulis `notulen.md`: keputusan, pemilik, tenggat, hal yang menunggu klien. Maksimal 20 baris.
6. Lapor ke user dalam bahasa Indonesia, 10 baris, keputusan klien di atas.

## Hemat token

- Peserta membaca ringkasan (`status.md`, `graphify-out/GRAPH_REPORT.md` kalau ada), bukan seluruh berkas job.
- Rapat pagi tidak memanggil agen yang tidak punya agenda hari itu.
- Tidak ada putaran debat kedua kecuali ada konflik nyata. Konflik yang tidak selesai naik ke klien.
- Batas harian dari `cfo` berlaku. Batas tercapai, rapat berhenti dan alasannya dicatat di notulen.

7. Kirim ringkasan notulen ke pemilik: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/telegram_bot.py" kirim --jenis rapat --judul "<tanggal> <jenis>" --berkas <notulen.md>`.
