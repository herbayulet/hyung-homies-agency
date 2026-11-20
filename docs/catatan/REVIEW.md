# Review keamanan: Bodila51/gtavi-claudecode

- Commit dibaca: `dd95d393c6f74fe2ac14b0239f8826691e5dcb0e` (19 Nov 2026, shallow clone `--depth 1`, tanpa submodule)
- Tanggal review: 2026-11-20
- Metode: baca statis (grep pola berbahaya + baca manual file kunci). Tidak ada kode yang dijalankan, tidak ada `pip install`.
- Salinan kode: `./source/` (tanpa `.git`)

## Kesimpulan

Tidak ditemukan malware, backdoor, atau pencurian data di commit ini. Ini toolkit clipping video biasa.
Risiko yang tersisa ada di rantai dependensi dan di perubahan commit berikutnya, bukan di kode saat ini.
Ini bukan jaminan mutlak: review ini hanya membaca, tidak menjalankan.

## Yang diperiksa dan hasilnya

| Area | Hasil |
|---|---|
| `eval`, `exec`, `os.system`, `shell=True`, `pickle`, `base64`, `marshal`, `ctypes` | Tidak ada |
| `subprocess` | Hanya `common.py`, `live.py`: memanggil `ffmpeg` dan `yt-dlp` dengan argumen list (bukan shell) |
| Hook, `setup.py`, `*.sh`, `.pth`, `.claude/settings.json` | Tidak ada. Plugin hanya mendaftarkan `./skills/` |
| Akses kredensial (`.ssh`, keyring, `.env`) | Tidak ada. `os.environ` hanya baca `TWITCH_CLIENT_ID`, `TWITCH_TOKEN`, `CLIP_DESK_HOME`, `LOCALAPPDATA` |
| Hapus file | Hanya `unlink` file temp segmen di folder job sendiri (`live.py`) |
| Tulis file | Folder job/proyek dan `~/.cache/gtavi-claudecode/models/` |
| Jaringan | Twitch GQL dan IRC anonim, Kick API, Reddit JSON publik, YouTube (via yt-dlp), Google Translate (via deep-translator), edge-tts, satu unduhan model ONNX dari `github.com/opencv/opencv_zoo` |
| Pola prompt injection di `skills/*/SKILL.md` | Tidak ada. Skill hanya berisi instruksi alur kerja. `playbook.md` malah menyuruh tanya dulu sebelum bayar apa pun |

## Hal yang perlu diwaspadai

1. `requirements.txt` memakai `>=` tanpa pin versi. `yt-dlp[default]>=2026.10.26`, `faster-whisper`, `opencv-python-headless`, dan lainnya akan menarik versi terbaru saat install. Risiko supply chain ada di sini. Pasang di venv terpisah.
2. Skill `setup` menyuruh Claude menjalankan `sudo apt install -y ffmpeg` (Linux) dan `pip install -U -r requirements.txt` ("ulangi tiap minggu"). Kalau dipasang sebagai plugin, tolak perintah `sudo` dan install ke venv.
3. `facecam.py` mengunduh model `.onnx` dari `opencv_zoo/raw/main` (branch `main`, tidak dipin ke commit). Isinya bisa berubah. Hanya dicek ukuran file > 100 KB, tanpa checksum.
4. `twitch.py` memakai Client-Id web publik Twitch lewat endpoint GQL tak resmi. Ini bukan API resmi dan bisa melanggar ToS atau berhenti jalan.
5. `scripts/cut.py` memuat regex kata kasar dan hinaan SARA (untuk filter profanity), jadi grep kata itu di repo akan muncul. Itu bukan konten berbahaya.
6. README mengklaim "bisa hasilkan uang". Sumber promosi di X menyebut $15k/bulan. Itu klaim pemasaran. README sendiri bilang "No income is promised".
7. Repo baru, viral cepat, pemilik tidak punya rekam jejak panjang. Pemilik bisa mendorong commit berbahaya lewat update nanti. Untuk fork (`lemmmert-wq`, `coach-raffael`, `rmrsz`), baca ulang karena sebagian menambah `server`, `infra`, `dashboard`.

## Cara pakai aman kalau mau mencoba

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt     # idealnya di VM/container
```

- Pin ke commit `dd95d39` (`git checkout dd95d39`), jangan ikut `main`.
- Sebelum `/plugin marketplace add`, ingat plugin langsung memuat 16 skill yang bisa menyuruh Claude menjalankan perintah.
- Jangan set `TWITCH_TOKEN` akun utama.
- Clipping konten streamer perlu izin/kampanye resmi. Platform tidak membayar repost, dan hak cipta bisa kena takedown.

## Yang dipelajari dari strukturnya (untuk belajar)

- Plugin Claude Code = `.claude-plugin/plugin.json` + folder `skills/`, tiap skill satu `SKILL.md` dengan frontmatter `name` dan `description` (description menentukan kapan skill dipicu).
- Skill memanggil skrip Python lewat `${CLAUDE_PLUGIN_ROOT}/scripts/...`. Logika berat ada di skrip, bukan di prompt.
- `.claude-plugin/marketplace.json` dengan `source: "./"` membuat satu repo jadi marketplace sekaligus plugin.
- Pipeline klip: `yt-dlp` unduh, `faster-whisper` transkrip, skor momen (lonjakan volume + kata hype + chat), `ffmpeg` potong 1080x1920 dengan caption `.ass`, normalisasi -14 LUFS.
