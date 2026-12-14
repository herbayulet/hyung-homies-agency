# Storyboard: Duitnya Jatuh

Tanggal: 2026-12-11. Episode 1 motion comic.
Format: 1080x1920, 30 fps, 30 detik, bahasa Indonesia.
Panel: hasil ChatGPT dari storyboard sheet, dipotong dan di-upscale ke 1080.

## Cast

| Karakter | Ciri | Suara |
|---|---|---|
| Budi | Hoodie merah, rambut hitam berantakan, lelah | `id-ID-ArdiNeural`, -4% |
| Sari | Jas hujan kuning, syal teal, bob hitam | `id-ID-GadisNeural`, +2% |
| Sopir | Budi dengan topi dan jaket sopir navy | `id-ID-ArdiNeural`, -4% |

## Timeline

| Beat | Waktu | Panel | Isi | Dialog |
|---|---|---|---|---|
| 1 | 0.0-5.0 | P1 | Halte malam, keduanya berdiri berjauhan. Hook | - |
| 2 | 5.0-8.0 | P2 | Bus datang dari kiri, keduanya menoleh | - |
| 3 | 8.0-12.0 | P3 | Sari menunjuk ke bawah | SARI: Mas, duitnya jatuh. |
| 4 | 12.0-16.0 | P4 | Sari naik bus, Budi masih melihat ke bawah | BUDI: Hah? |
| 5 | 16.0-19.0 | P5 | Budi sendirian, bus pergi, koin di aspal | - |
| 6 | 19.0-22.0 | P6 | Dalam bus, Sari tersenyum puas | SARI: Gampang. |
| 7 | 22.0-27.0 | P7 | Cermin memperlihatkan Budi sebagai sopir | BUDI: Duitnya nggak jatuh. / Karcis? |
| 8 | 27.0-30.0 | End card | Moral dan teaser | - |

## Hook

Teks di frame pertama, keluar sekitar detik 3:

```
JANGAN PERCAYA
ORANG DI HALTE.
```

## Audio

| Elemen | Waktu | Catatan |
|---|---|---|
| Hujan | 0-30 | Bed utama |
| Mesin bus | 4.5-14.5 | Rendah, naik saat bus datang |
| Angin rem | 6.2 | Bus berhenti |
| Pintu buka | 9.3 | Sari naik |
| Pintu tutup | 12.15 | Bus siap jalan |
| Koin jatuh | 16.3 | Koin Budi |
| Hum interior | 19-27 | Dalam bus |
| Voice | 8.6, 12.9, 19.4, 22.2, 25.2 | TTS Indonesia |
| Master | -14 LUFS | Stereo 48 kHz |

## Visual

- Panel ditampilkan utuh selebar frame, dengan latar blur dari gambar yang sama.
- Kamera push pelan 1.01 sampai 1.08, tanpa pan besar.
- Hujan overlay hanya di panel luar ruangan.
- Caption bawah: nama karakter amber, dialog putih.
- Wajah Sari dan Budi tidak tertutup di semua panel.

## File

- Panel asli: `jobs/studio/queue-v3/panels/`
- Panel siap render: `studio/remotion/public/panels/`
- Audio: `studio/remotion/public/audio/v3/mix.wav`
- Komposisi: `studio/remotion/src/episodes/queue-v3/`
- Output: `studio/remotion/out/duitnya-jatuh.mp4`
