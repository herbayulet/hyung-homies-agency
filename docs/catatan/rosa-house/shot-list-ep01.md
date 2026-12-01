# Shot list episode 1: Maya pulang, Ray ingin rumah itu

Dibuat 1 Desember 2026. Untuk Google Flow (Veo 3.1 Lite). Semua shot wajib **gerak nyata**, bukan gambar diam.

## Cara pakai

1. Buka Flow, pilih mode **Frames to video** atau **Ingredients to video**, rasio **9:16**.
2. Unggah gambar acuan sebagai *ingredients*: `brand/halaman/profil-maya-320.jpg` (Maya), gambar Rosa, gambar Ray, dan `brand/halaman/sampul-851x315.jpg` (rumah).
3. Tempel satu prompt per shot, durasi 4 sampai 5 detik.
4. Unduh hasilnya ke `jobs/maya-ep01/shots/`, namai `01.mp4`, `02.mp4`, sampai `11.mp4`.
5. Kalau semua sudah ada, jalankan:
   `python3 -I scripts/episode.py jobs/maya-ep01 --hook "She came home with nothing. Ray wants the house." --shot-max 5`
   (`--shot-max 5` memotong tiap shot Flow yang 8 detik jadi 5 detik, supaya 11 shot tetap di bawah 60 detik)
6. Kuota gratis 50 kredit per hari, satu klip Lite 10 kredit. Jadi 5 shot per hari, satu episode selesai dalam 2 sampai 3 hari.

Aturan yang tidak boleh dilanggar: tanpa teks di dalam gambar, tanpa subtitle, tanpa logo, satu lokasi (rumah itu), wajah konsisten dengan gambar acuan.

## Shot

### 01. Maya datang (4 detik)
Kamera: dorong pelan ke depan dari jalan.
```
Vertical 9:16 cinematic shot, dusk, working-class street. Maya, the same woman as the reference image, 34, worn grey knit sweater, walks toward the old two-storey house carrying one small canvas bag. She walks slowly, tired, looking up at the house. Slow push-in from behind and slightly to the side. Overcast blue-grey light, one warm yellow window. Documentary realism, muted colours, film grain. No text, no subtitles, no logo.
```

### 02. Berhenti di tangga (4 detik)
Kamera: tangan sedikit goyang, setinggi mata.
```
Vertical 9:16. Maya stops at the cracked front step of the old house and looks up at the porch. Her jaw tightens, she exhales. Handheld camera at eye level, slight drift, shallow depth of field on her face, house soft behind. Dusk, cold light, warm window glow on her cheek. Documentary realism, film grain. No text, no subtitles, no logo.
```

### 03. Ray di pintu (4 detik)
Kamera: statis, zoom sangat pelan.
```
Vertical 9:16. Ray, the same man as the reference image, 38, dark jacket over a creased shirt, opens the chipped green front door of the old house and leans on the frame with a self-satisfied half smile, arms crossed. He looks down at someone off camera. Slow zoom in. Flat overcast light from the porch. Documentary realism, muted colours, film grain. No text, no subtitles, no logo.
```

### 04. Diblokir di ambang (5 detik)
Kamera: over the shoulder Maya.
```
Vertical 9:16. Over Maya's shoulder: she stands on the porch holding her canvas bag with both hands, Ray fills the doorway, not stepping aside. She holds the bag tighter. Ray says something short, chin lifted. Camera behind Maya, slow drift left, both faces partly visible, shallow focus. Dusk, cold light. Documentary realism, film grain. No text, no subtitles, no logo.
```

### 05. Ray mempersilakan dengan sinis (4 detik)
Kamera: pan mengikuti gerak tangannya.
```
Vertical 9:16 interior hallway of an old house, worn wallpaper, dim. Ray walks in ahead of Maya and gestures wide at the staircase with a mocking shrug, as if showing a guest to a small room. Camera pans with him, then settles. Single warm bulb, deep shadows. Documentary realism, muted colours, film grain. No text, no subtitles, no logo.
```

### 06. Wajah Maya (4 detik)
Kamera: statis, close-up.
```
Vertical 9:16 close-up. Maya stands still in the dim hallway, holding her bag, jaw set, eyes wet but not crying, breathing once through the nose. She says nothing. Static camera, very shallow depth of field, background dark and soft. One warm bulb from the side. Natural skin texture, no beauty retouching. Documentary realism, film grain. No text, no subtitles, no logo.
```

### 07. Rosa di dapur (5 detik)
Kamera: dolly pelan ke samping.
```
Vertical 9:16. Rosa, the same woman as the reference image, 62, silver-grey hair in a low bun, dark high-necked blouse, sits at a worn kitchen table peeling potatoes into a bowl. She does not look up. Slow sideways dolly. Old kitchen, faded cabinets, one hanging bulb, evening. Documentary realism, muted colours, film grain. No text, no subtitles, no logo.
```

### 08. Ray meninggikan suara (4 detik)
Kamera: handheld, ikut gerak.
```
Vertical 9:16. In the hallway Ray raises his voice and points toward the front door, then toward the stairs, demanding. His face is close to the camera for a moment. Handheld camera, slight shake, warm bulb light, deep shadows. Documentary realism, film grain. No text, no subtitles, no logo.
```

### 09. Rosa berdiri (4 detik)
Kamera: tracking mengikuti.
```
Vertical 9:16. Rosa sets the potato and knife down, wipes her hands on a cloth, stands and walks out of the kitchen toward the hallway without a word. Camera tracks her from behind, then to her side as she passes the doorway. Old house, dim warm light. Documentary realism, muted colours, film grain. No text, no subtitles, no logo.
```

### 10. Pintu ditutup (5 detik)
Kamera: statis, dua sosok dalam bingkai.
```
Vertical 9:16. Rosa stands at the open front door, one hand on the chipped green door, and looks at Ray without expression. Ray steps out onto the porch. Rosa closes the door on him, slowly, and the latch clicks. Static camera inside the hallway, dusk light narrowing to a line then gone. Documentary realism, film grain. No text, no subtitles, no logo.
```

### 11. Maya sendiri (4 detik)
Kamera: statis, lalu Maya menoleh ke kamera.
```
Vertical 9:16. Maya stands alone in the dim hallway, bag still in her hands, looking at the closed front door. After a beat she turns her head toward the camera. Her face gives nothing away. Static camera, shallow depth of field, one warm bulb. Documentary realism, muted colours, film grain. No text, no subtitles, no logo.
```

## Setelah shot terkumpul

- Total 47 detik, di atas minimum Reels 10 detik, di bawah batas 60 detik.
- Narasi `edge-tts`: satu suara untuk Maya, satu untuk Ray, satu untuk Rosa. Belum terpasang.
- Caption kecil di bawah, jangan menutupi sebagian besar bingkai.
- Nyalakan penanda konten sintetis saat unggah.
