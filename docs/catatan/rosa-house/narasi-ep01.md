# Narasi episode 1: Maya pulang

Suara: Maya, orang pertama, bahasa Inggris. Tanpa dialog di layar, jadi tidak ada masalah bibir tidak sinkron.

## Teks

```
I came back with one bag. That is all that is left.
Ray was already standing in the doorway, like the house belonged to him.
He said I could keep my old room, if I paid rent.
Mom did not say a word. She peeled potatoes and listened.
I asked him why he needs the money so badly. He laughed.
Then Mom wiped her hands, walked to the front door, and closed it in his face.
She did not look at me. She said, sleep. Tomorrow we talk about the house.
I do not know what she meant.
But Ray does.
```

## Perintah

```
.venv/bin/edge-tts --voice en-US-JennyNeural --rate=-8% --pitch=-2Hz \
  --file docs/catatan/rosa-house/narasi-ep01.txt \
  --write-media jobs/maya-ep01/voice/maya.mp3
```

Satu suara untuk seluruh episode. Kalau nanti butuh suara Ray dan Rosa untuk episode lain, pakai `en-US-GuyNeural` (Ray) dan `en-GB-SoniaNeural` (Rosa), jangan diganti-ganti antar episode.
