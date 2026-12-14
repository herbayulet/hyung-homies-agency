---
name: studio-creative
description: Alur creative intelligence studio animasi Hyung Homies. Dari ide orisinal, tiga naskah alternatif, skor gerbang, sampai satu naskah disetujui manusia. Belum menyentuh aset atau video.
---

# Studio Creative

Kamu pemanggil. Alur ini hanya untuk ide, naskah, dan skor. Tidak ada image, TTS, video, publish, atau API berbayar.

Baca `docs/catatan/STUDIO-PHASE1-SPEC.md` sebelum mulai.

## Prasyarat

1. Jalankan `python3 -m studio init`.
2. Cek `python3 -m studio project list`.
3. Kalau belum ada proyek, buat:
   `python3 -m studio project add --slug hyung-homies --title "Hyung Homies" --language en`
4. Catat `project_id`.

## Urutan

1. Panggil `idea-researcher` dengan `project_id` dan minta 5 idea card. Agen hanya menulis JSON.
2. Setelah agen kembali, jalankan `python3 -m studio idea add --project <project_id> --json <path>` untuk setiap idea card.
3. Tampilkan ringkasan ide ke manusia. Jangan memilih sendiri.
4. Setelah manusia memilih, jalankan `python3 -m studio idea approve <id> --note "<alasan>"`.
5. Simpan ide terpilih untuk dibaca subagen:
   `python3 -m studio idea show <id> > jobs/studio/in/idea-<id>.json`
6. Panggil `script-writer` tiga kali untuk ide yang sama. Beri path file ide dari langkah 5. Agen hanya menulis JSON.
7. Setelah agen kembali, jalankan `python3 -m studio script add --idea <idea_id> --json <path>` untuk setiap naskah.
8. Simpan naskah untuk dibaca penilai:
   `python3 -m studio script show <id> > jobs/studio/in/script-<id>.json`
9. Panggil `story-analyst` untuk setiap naskah. Beri path file naskah dari langkah 8. Jangan memakai penulis yang sama sebagai penilai. Agen hanya menulis JSON.
10. Setelah agen kembali, jalankan `python3 -m studio score add --script <script_id> --json <path>`.
11. Tampilkan tabel: id, judul, total, verdict, kekuatan, kelemahan.
12. Manusia memilih satu. Jalankan `python3 -m studio script approve <id> --note "<alasan>"`.
13. Jalankan `python3 -m studio export`.
14. Laporkan maksimal 15 baris: ide, tiga naskah, skor, naskah disetujui, path export.

## Aturan keras

- Bahasa teks publik Inggris. Catatan internal Indonesia.
- Subagen tidak punya Bash. Hanya orchestrator dan pemilik yang menjalankan CLI, termasuk approve.
- Tidak ada approve otomatis. Hanya manusia yang menyetujui.
- Tidak ada klaim viral. Skor hanya alat bantu.
- Jangan menyalin kreator, karakter, merek, atau cerita pihak lain.
- Jangan menyentuh pipeline GTA. Jangan mengubah `skills/agency/**`.
- Kalau agen gagal dua kali, berhenti dan laporkan. Jangan mengulang tanpa batas.

## Perintah

```bash
python3 -m studio init
python3 -m studio project add --slug hyung-homies --title "Hyung Homies" --language en
python3 -m studio idea list
python3 -m studio idea show <id>
python3 -m studio idea approve <id> --note "pilih untuk naskah"
python3 -m studio script list
python3 -m studio script show <id>
python3 -m studio score list --script <id>
python3 -m studio script approve <id> --note "setuju produksi"
python3 -m studio export
```
