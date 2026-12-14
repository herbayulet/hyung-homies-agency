# Storyboard: The Last Honest Queue

Tanggal: 2026-12-11.
Format: 1080x1920, 30 fps, 30 detik, bahasa Inggris.
Engine: Remotion dengan rig karakter 2D. Bukan cutout FFmpeg.

## Karakter

| Karakter | Look | Catatan |
|---|---|---|
| Budi | Hoodie merah, rambut gelap, mata lelah | Pekerja shift malam, mudah berbohong kecil |
| Sari | Jas hujan kuning, bob hitam, syal teal | Perawat, tajam, tidak percaya omongan |
| Clerk | Seragam biru pucat, kacamata, clipboard | Petugas antrean, sopan, tidak manusiawi |

## Rencana shot

| Shot | Waktu | Durasi | Set dan kamera | Aksi | Dialog | Ekspresi | Catatan |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-3.0 | 3.0 | Bus stop malam, wide, slow push in | Hujan. Budi dan Sari berdiri di bawah shelter. Papan 9:15 menyala. Jam tanpa jarum di kanan | - | Budi lelah, Sari datar | Hook text: EVERYONE IN THIS QUEUE IS LYING. Muncul 0.5-2.5 detik |
| 2 | 3.0-7.0 | 4.0 | Medium two-shot, slight push | Budi menunjuk papan 9:15. Sari menoleh ke Budi, lalu ke jam | BUDI: This is the line for the 9:15. | Budi yakin, Sari curiga | Tangan Budi menunjuk, kepala Sari turn 0.6 |
| 3 | 7.0-10.0 | 3.0 | Close-up Sari, static | Sari melihat jam kosong, lalu balik ke Budi | SARI: There is no 9:15. | Sari datar, mata tajam | Blink di awal, head tilt kecil |
| 4 | 10.0-13.0 | 3.0 | Insert jam tanpa jarum, slow zoom | Hujan menetes di jam. Lampu papan flicker | - | - | Clock tick, low drone naik |
| 5 | 13.0-17.0 | 4.0 | Medium wide, track ke kanan | Budi melangkah maju melewati Sari. Bayangannya tertinggal panjang di lantai | BUDI: I was here first. | Budi defensif, Sari jengkel | Walk pose 2 langkah, shadow stretch |
| 6 | 17.0-21.0 | 4.0 | Medium, tilt down ke bayangan | Sari menunjuk bayangan. Budi melihat ke bawah. Bayangan bergerak sedikit sendiri | SARI: Then why is your shadow last? | Sari tajam, Budi panik | Shadow delay 4 frame, Budi squash kecil |
| 7 | 21.0-26.5 | 5.5 | Medium two-shot, slow push | Clerk muncul di bawah lampu dengan clipboard. Budi berhenti di depan counter | CLERK: Name? BUDI: I think you know. | Clerk sopan, Budi kalah | Lamp flicker, counter, stamp SFX |
| 8 | 26.5-30.0 | 3.5 | End card, static | Teks payoff dan logo. Bayangan Budi melambai di belakang teks | - | - | SMALL LIES MAKE LONG QUEUES. HYUNG HOMIES |

## Audio

| Elemen | Detail |
|---|---|
| Voice Budi | English, rendah, lelah, tempo lambat |
| Voice Sari | English, datar, tajam, tempo normal |
| Voice Clerk | English, sopan, birokratis, tempo lambat |
| Rain | Loop lembut, naik di shot 4 |
| Drone | Nada rendah, naik sampai shot 7 |
| SFX | Clock tick, langkah, stamp, flicker |
| Master | -14 LUFS, stereo 48 kHz |

## Animasi yang wajib terlihat

- Blink setiap 2 sampai 4 detik.
- Head turn saat dialog.
- Tangan menunjuk papan, tangan Sari terlipat.
- Langkah Budi dengan foot plant, bukan geser.
- Bayangan tertinggal dan bergerak sendiri.
- Clerk muncul dengan fade dan lamp flicker.
- Kamera push dan pan halus, bukan cut statis.

## Render

| Tahap | Isi | Output |
|---|---|---|
| Proof | Shot 1-3, 10 detik | `jobs/studio/pilot/remotion/proof.mp4` |
| Full | Shot 1-8, 30 detik | `jobs/studio/pilot/remotion/the-last-honest-queue-v2.mp4` |

Proof dirender dulu. Kalau gerak, ekspresi, dan timing sudah layak, lanjut full.

## Biaya

- Remotion: gratis untuk individu.
- Render: lokal.
- Voice: edge-tts gratis untuk proof. ElevenLabs opsional setelah proof.
- Image-to-video: tidak dipakai.
