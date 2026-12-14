# Prompt pack: Duitnya Jatuh

Untuk generate ulang semua panel dengan ChatGPT, menggantikan panel Canva.
Prompt gambar dalam bahasa Inggris karena model gambar lebih patuh. Panduan dalam bahasa Indonesia.

## Cara pakai

1. Buka ChatGPT, mulai chat baru, aktifkan image generation.
2. Tempel STYLE LOCK di bawah, kirim.
3. Generate character sheet dulu. Simpan sebagai `character-sheet.png`.
4. Untuk setiap panel, lampirkan `character-sheet.png` dan panel terakhir yang sudah bagus, lalu tempel prompt panelnya. Tambahkan kalimat: "Keep the exact same faces, outfits and art style as the references."
5. Satu panel satu generate. Kalau wajah atau pakaian melenceng, regenerate panel itu saja.
6. Simpan dengan nama persis: `p1-waiting.png`, `p2-bus-arrives.png`, `p3-trick.png`, `p4-boarding.png`, `p5-alone.png`, `p6-inside.png`, `p7-reveal.png`.
7. Kirim semua file ke saya. Saya normalisasi ke 1080x1920 dan rakit jadi motion comic.

## STYLE LOCK

```
Cinematic 2D animated film still, detailed hand-drawn line art, soft painterly
shading, moody teal and amber night lighting, heavy rain, wet reflective asphalt,
subtle film grain, realistic proportions with slightly stylized faces, vertical
9:16 portrait. No text, no logos, no watermark, no extra people.

Same two characters in every image:
BUDI: Indonesian man, late 20s, messy black hair, tired eyes, tan skin, dark red
hoodie, black jeans, black-and-white sneakers, hands usually in his hoodie pocket.
SARI: Indonesian woman, mid 20s, black bob with bangs, pale skin, teal scarf,
yellow raincoat, teal dress, black rain boots.

Setting: a rainy night bus stop in a tropical city, glass shelter, a lit sign that
reads 9:15, an analog clock with no hands, palm trees, wet street.
```

## Prompt 0: character sheet

```
Create a clean 2D animation character reference sheet, not a scene. Two full-body
characters standing side by side, front view, neutral standing poses, on a plain
warm gray background, even soft lighting. Left: BUDI, Indonesian man, late 20s,
messy black hair, tired eyes, tan skin, dark red hoodie, black jeans,
black-and-white sneakers. Right: SARI, Indonesian woman, mid 20s, black bob with
bangs, pale skin, teal scarf, yellow raincoat, teal dress, black rain boots. In the
corner, a small head-and-shoulders portrait of the same Budi wearing a navy bus
driver cap and a navy driver jacket over his red hoodie. Detailed line art,
vertical 9:16, no text labels, no props, no background scenery.
```

## Prompt 1: menunggu

```
Using the style lock and the attached character sheet: wide establishing shot.
Budi and Sari stand apart under the glass bus shelter at night, not looking at each
other. Budi has his hands in his hoodie pocket, tired. Sari has her arms crossed,
annoyed. Heavy rain, the lit 9:15 sign above, the handless analog clock on the right,
wet pavement reflecting teal and amber lights. Full bodies, both faces clearly
visible, a clear gap between them. Vertical 9:16. No text except the 9:15 sign.
```

## Prompt 2: bus datang

```
Using the style lock and the attached character sheet: the same two characters at
the same bus shelter. A city bus with warm lit windows and bright headlights pulls
up from the left, stopping at the shelter. Budi and Sari both look left at the bus,
still standing apart. Heavy rain, wet reflections, the 9:15 sign visible. Both faces
clear, no overlap. Vertical 9:16. No text except the 9:15 sign.
```

## Prompt 3: trik

```
Using the style lock and the attached character sheet: medium shot at the open bus
door. Sari stands on the right and points down at the wet pavement beside Budi with
a deadpan, innocent face. Budi stands on the left, bent slightly forward, looking
down at the ground, confused. The open bus door glows warm behind Sari. Their faces
are fully visible, wide gap between them, nobody covering anybody. Rain, night, teal
and amber lighting. Vertical 9:16. No text.
```

## Prompt 4: naik bus

```
Using the style lock and the attached character sheet: Sari steps up into the open
bus door, one hand on the door frame, looking back over her shoulder at Budi with a
small smirk. Budi is behind her on the left, still bent forward staring at the empty
pavement, realizing nothing. Warm light spills out of the bus door, rain outside.
Faces visible. Vertical 9:16. No text.
```

## Prompt 5: ditinggal

```
Using the style lock and the attached character sheet: wide shot of Budi alone under
the bus shelter, hands in his hoodie pocket, staring down at a single gold coin on
the wet pavement. The city bus drives away in the background, red taillights glowing
through the rain. His face is visible and annoyed. Sad, funny, lonely mood. Vertical
9:16. No text.
```

## Prompt 6: dalam bus

```
Using the style lock and the attached character sheet: interior of the night bus.
Sari stands in the aisle holding a yellow grab handle, three-quarter view, looking
back toward the rear window with a smug, satisfied smile. Empty seats, warm amber
interior light, rain-streaked windows, dark blue night outside. Her face is fully
visible and clearly lit. Vertical 9:16. No text.
```

## Prompt 7: reveal sopir

```
Using the style lock and the attached character sheet: interior of the night bus,
dramatic close shot. Sari's smug smile collapses into shock as she looks up at the
rectangular rearview mirror above her. Inside the mirror: Budi, the same man, now
wearing a navy bus driver cap and a navy driver jacket over his red hoodie, staring
back with a deadpan expression. Warm interior light, rain-streaked windows. Both
faces clearly visible. Vertical 9:16. No text.
```

## Catatan

- Kalau ChatGPT menghasilkan rasio 2:3 atau persegi, tidak masalah. Beri ruang kosong di kiri, kanan, atas, dan bawah. Saya akan crop dan scale ke 1080x1920.
- Kalau ada teks liar atau watermark, regenerate.
- Jangan ubah pakaian, warna, atau gaya rambut antar panel. Itu identitas channel.
- End card tidak perlu gambar. Itu digambar dari kode.
