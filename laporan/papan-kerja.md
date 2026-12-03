# Papan kerja bersama (Claude Code dan OpenCode)

Aturan: sebelum mulai tugas, baca berkas ini. Ambil tugas dengan menulis nama sesi dan jam di kolom "Pemegang". Tugas yang sudah dipegang sesi lain tidak disentuh. Selesai atau berhenti, ubah status dan tulis satu baris hasil. Satu berkas ini satu-satunya kanal koordinasi. Rahasia (kunci API) tidak pernah ditulis di sini.

Pemilik tugas bisa menukar pembagian kapan saja dengan satu kalimat.

## Pembagian peran

- **OpenCode:** semua yang menyentuh Toonflow (pasang, provider gambar dan video, uji satu shot Maya), plus pekerjaan yang sudah berjalan di sesinya.
- **Claude Code:** keluar dari proyek ini atas keputusan pemilik (2 Des). Semua tugasnya dialihkan ke OpenCode. Satu-satunya yang tersisa dari Claude Code adalah catatan serah terima di bawah.

## Tugas

| Tugas | Pemegang | Status | Hasil |
|---|---|---|---|
| Toonflow terpasang di Docker, provider teks OpenCode Go | OpenCode | selesai | jalan di 127.0.0.1:3000, proyek maya-reyes |
| Provider gambar dan video Toonflow, uji satu shot Maya | OpenCode (sesi ses_dcb281b9affetRDg6y1P3gi1FE, 11:44) | tertahan | Provider teks OpenCode Go jalan. Media belum: Go tidak punya model gambar/video, Toonflow Official minta login+recharge, tidak ada kunci API media. Uji satu shot baru sebatas impor `01.mp4` ke node video, bukan generate. |
| Pindah folder `/tmp/opencode/Toonflow-app` ke `~/tools/` | OpenCode (sesi ses_dcb281b9affetRDg6y1P3gi1FE, 11:44) | selesai | Pindah ke `~/tools/Toonflow-app`, container tetap jalan. |
| Matikan telemetri Toonflow (`dataCollectionEnabled`) | OpenCode (sesi ses_dcb281b9affetRDg6y1P3gi1FE, 11:44) | selesai | `dataCollectionEnabled: false` di `/app/data/settings.json`. |
| Koreksi catatan 30 Nov: endpoint OpenCode Go tidak punya model gambar atau video | Claude Code (2 Des 11:45) | selesai | catatan koreksi ditambahkan di akhir `keputusan/2026-11-30-batas-biaya-dan-urutan.md` |
| Bandingkan biaya dan lisensi API video (Seedance, Wan, lainnya) | OpenCode (dialihkan dari Claude Code) | belum diambil | Claude Code tidak punya akses web. Cek harga dan syarat komersial di halaman penyedia, bandingkan dengan batas Rp15.000/hari. |
| Shot 03 sampai 07 Rosa's House | pemilik | menunggu | via Flow atau Toonflow, tergantung hasil uji |
| Daftar 20 ide Adobe Stock | Claude Code | selesai | `docs/catatan/ADOBE-STOCK-BATCH-1.md` |
| Perbaiki perakitan episode: caption kecil di bawah, tanpa blur-pad atau foto diam | OpenCode (dialihkan dari Claude Code) | belum diambil | `scripts/episode.py`, lihat catatan serah terima |
| Rakit episode 1 | OpenCode (dialihkan dari Claude Code) | ditahan: kualitas | jangan lanjut shot 03 sampai 07 sebelum standar lolos shot terpenuhi |

## Catatan serah terima dari Claude Code (2 Des 2026)

Pemilik melanjutkan hanya dengan OpenCode. Hasil pemeriksaan pratinjau episode 1 (`jobs/maya-ep01-preview/`, frame hook, tengah, dan Ray):

1. Frame Ray adalah foto diam persegi di tengah dengan latar wajah yang sama diperbesar dan di-blur. Ini bukan video generate. Format `static video` ditolak monetisasi Meta (lihat `keputusan/2026-12-01-jalur-sah-drama.md`). Tidak boleh tayang.
2. Frame tengah hanya close-up wajah Ray menatap kamera tanpa aksi, tanpa Maya, tanpa rumah.
3. Caption di frame hook berupa kotak hitam besar di bagian atas dan menutupi sekitar seperempat gambar. Aturan: caption kecil di bagian bawah.
4. Hook membahas Maya, tapi Maya tidak muncul di frame hook.
5. Pemilik menilai hasil kemarin kurang. Belum ditanyakan bagian mana yang paling mengganggu (wajah tidak mirip, gerak, kualitas).

Standar lolos per shot yang diusulkan: gerak nyata, wajah sama dengan gambar acuan, bingkai penuh 9:16 tanpa blur-pad, ada Maya atau aksi yang menjelaskan cerita. Uji satu shot dulu, nilai bersama pemilik, baru lanjut.

Fakta yang sudah dipastikan: endpoint OpenCode Go hanya punya model teks dan embedding (tidak ada gambar atau video). Toonflow Official butuh login dan recharge. Kunci API media belum ada, dan pemilik yang harus membuat akun dan top-up. Jalur gratis yang berlaku untuk video: Flow (50 kredit per hari, Veo 3.1 Lite, 10 kredit per klip).

Shot-list, narasi, dan prompt gambar ada di `docs/catatan/rosa-house/`. Daftar 20 ide Adobe Stock sudah jadi di `docs/catatan/ADOBE-STOCK-BATCH-1.md` (aturan konten AI Adobe belum dibaca, status DUGAAN).
