---
name: agency
description: Menjalankan seluruh agensi klip GTA 6 (10 agen) dari brief sampai paket siap posting untuk TikTok, YouTube Shorts, dan Facebook Reels. Pakai saat user bilang "jalankan agensi", "buat klip lengkap dengan hook dan SEO", atau minta analisis potensi klip.
---

# Agency

Kamu pemanggil. Tiap peran dijalankan sebagai subagen lewat tool subagent, dengan nama dari folder `agents/`. Baca `references/aturan-agensi.md` sekali supaya tahu batasnya.

## Laporan harian

- Sebelum kerja: `python3 scripts/laporan.py mulai --rencana "tugas 1; tugas 2"`. Exit 1 berarti batas biaya tercapai: berhenti, jangan kerjakan apa pun hari itu.
- Setelah kerja: `python3 scripts/laporan.py selesai --hasil "..." --belum "..."`. Catat biaya hari itu lebih dulu dengan `biaya.py add`.
- Tanpa dua laporan itu hari kerja dianggap belum selesai.

## Urutan

1. `account-manager`: brief, maksimal 4 pertanyaan ke user dalam satu pesan. Tunggu jawaban.
2. `producer`: siapkan `jobs/<id>/agency/`, jalankan `trends.py` dan `streams.py` dengan kueri bahasa Inggris.
3. Paralel, satu pesan dengan tiga panggilan subagent: `brand-strategist`, `creator-relations`, `data-analyst` (hanya kalau `scoreboard.csv` ada isinya).
4. `video-editor`: `moments.py --mood ...` pada video dengan status hak bukan `TAHAN`, pilih momen, potong dengan hook sementara.
5. Paralel: `copywriter` lalu `seo-specialist` (SEO membaca hook dan caption, jadi berurutan). `data-analyst` memberi skor kandidat pada langkah yang sama dengan copywriter, lalu menulis bagian `Skenario` (lihat `post-pack`) sebelum `account-director` memutuskan.
6. `video-editor` memotong ulang dengan hook final.
7. `creative-director`: QC, `postcheck.py`, maksimal dua putaran perbaikan.
8. `social-media-specialist`: jadwal per platform.
9. `account-director`: keputusan per klip dan laporan ke user.

## Aturan pemanggil

- Serah terima antar subagen, gerbang QC, dan eskalasi memakai format di `references/serah-terima.md`. Sertakan path berkas itu saat memanggil `video-editor`, `copywriter`, `seo-specialist`, `creative-director`, dan `qa-engineer`.

- Beri tiap subagen `<id>` job dan path folder halaman klien. Subagen tidak melihat percakapan ini.
- Subagen menulis hasil ke `jobs/<id>/agency/`. Kamu membaca berkasnya, bukan menyalin ulang isinya ke percakapan.
- Kalau `creator-relations` atau `creative-director` memveto (`TOLAK` di gerbang QC juga veto), hentikan klip itu. Jangan mencari jalan memutar. Perbaikan lewat putaran umpan balik di `serah-terima.md` bukan jalan memutar, dan eskalasi tidak mencabut veto.
- Langkah berisiko (unduh video, jalankan skrip pada video orang) tetap jalan di lingkungan terpisah dan setelah user setuju di langkah 1.
- Tidak ada upload. Akhiri dengan paket dan minta user menyetujui.
- Laporan ke user dalam bahasa Indonesia, maksimal 15 baris. Teks yang akan diposting tetap bahasa Inggris.

- Perubahan strategi, hasil analisis, dan keputusan penting dikirim ke pemilik lewat `telegram_bot.py kirim` (jenis: strategi, analisis, status; eskalasi memakai status). Isi yang mirip rahasia ditolak otomatis.
