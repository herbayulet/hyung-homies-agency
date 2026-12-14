# Audit studio animasi

Tanggal: 2026-12-11.
Repo: `~/learn/hyung-homies-agency/source`.
Sifat: audit baca dan uji lokal. Tidak ada kode produksi yang diubah saat audit.

## 1. Keputusan pemilik

| Topik | Keputusan |
|---|---|
| Repo | `~/learn/hyung-homies-agency/source` |
| GTA | Skip dulu, pipeline lama dibekukan dan tidak dihapus |
| Persetujuan | Manusia menyetujui setiap gate. Tidak ada publish otomatis |
| Bahasa | Inggris dulu untuk jangkauan luas |
| Biaya | Maksimalkan free tier, hasil tetap layak tayang |
| Canva | Diintegrasikan untuk cover dan layout, bukan renderer animasi |
| Remotion | Dilewati untuk MVP |
| Dasbor | Perluas `kantor/` |
| Agen | 5 agen baru disetujui, dibuat bertahap |
| Provider | Google AI Studio dan Cloudflare untuk mulai |

## 2. Arsitektur saat ini

Repo ini adalah agensi klip GTA VI dan editor footage POV sepeda. Bentuknya kumpulan CLI Python, bukan aplikasi dengan backend dan database.

| Bagian | Isi | Status |
|---|---|---|
| `scripts/` | 29 skrip Python, 4.776 baris | Sebagian berjalan, selftest lulus |
| `cut.py` | Klip 1080x1920, ASS caption, hook, layout, loudness | Teruji tanpa jaringan |
| `edit_pov.py` | Potong, stabilize, ramp, look, zoom, join, loudness | Teruji |
| `moments.py` | Cari momen dari transkrip dan loudness | Belum teruji di video nyata |
| `check.py` | Cek metadata klip | Hanya metadata |
| `agents/` | 21 peran markdown | Terkonversi ke `.opencode/agents/` |
| `skills/` | 21 skill | Aktif |
| `kantor/` | React 19 + Vite 7, pixel art isometrik | Build dan test lulus |
| Data | `jobs/`, CSV biaya dan scoreboard | Tidak ada database |
| AI | Tidak ada LLM untuk ide, naskah, skor. Tidak ada image generation | Belum ada |

Runtime mesin ini: Python 3.12.3, Node 22.22.0, FFmpeg 6.1.1, OpenCode 2.4.4, 8 CPU, RAM 15 GB, tanpa GPU NVIDIA.

## 3. Yang bisa dipakai ulang

- Render FFmpeg di `scripts/cut.py` dan `scripts/edit_pov.py`: caption ASS, layout, transisi, loudness -14 LUFS.
- Pembungkus proses di `scripts/common.py`: `run`, `ffprobe`, `tool`.
- Konvensi `jobs/<id>/` untuk menyimpan artefak per produksi.
- Gerbang LOLOS/TOLAK di `skills/agency/references/serah-terima.md`.
- Tabel izin `skills/agency/references/tabel-izin.md`.
- Pencatat biaya dan performa di `scripts/biaya.py` dan `scripts/scoreboard.py`.
- Server loopback dan kanvas karakter di `scripts/kantor.py` dan `kantor/src/`.
- Konversi agen OpenCode di `scripts/opencode_agents.py`.
- Pemeriksa tulisan `scripts/postcheck.py`.
- Caption multibahasa dan voice draf di `scripts/translate.py`.

## 4. Yang belum ada

- Database produksi untuk ide, naskah, skor, karakter, storyboard, aset, render, QA, revisi, publikasi, analitik.
- Orkestrasi LLM untuk ide dan naskah terstruktur.
- Character Bible dan konsistensi visual.
- Skema storyboard JSON dan validator.
- Adapter image, TTS, SFX, dan video.
- Renderer animasi. Yang ada baru editor footage nyata.
- QA visual dan audio otomatis, plus revision loop berbiaya.
- Dasbor CRUD. `kantor/` baru visualisasi.
- Publishing pack dan analitik.
- Manajemen kunci API dan metering biaya per provider.
- CI. `gerbang.py` baru hook lokal.

## 5. Arsitektur multi-agen yang disarankan

Prinsip: agen memutuskan, skrip mengeksekusi. Render, validasi, dan pencatatan biaya harus deterministik.

Dua jalur dipisahkan:

1. Klip GTA dan sepeda tetap ada sebagai mesin pemasukan, tetapi dibekukan sampai diminta.
2. Studio animasi dibangun terpisah dan memakai infrastruktur yang sama.

| Peran diminta | Rencana |
|---|---|
| Idea Researcher | Agen baru `idea-researcher` |
| Script Writer | Agen baru `script-writer` |
| Story Analyst | Agen baru `story-analyst`, gerbang skor |
| Character Designer | Agen baru, Phase 2 |
| Character & Story Matcher | `producer` diperluas |
| Storyboard Planner | Agen baru, Phase 3 |
| Visual Production | Skrip adapter, dikendalikan `producer` |
| Video Production | `video-editor` dan `software-engineer` diperluas |
| Video QA | `qa-engineer` dan `creative-director` diperluas |
| Revision | `producer` sebagai loop controller |
| Publishing & Analytics | `social-media-specialist`, `seo-specialist`, `data-analyst` |

Status produksi:

`IDEA -> SCRIPT_DRAFT -> SCRIPT_SCORED -> SCRIPT_APPROVED -> CHARACTER_MATCHED -> STORYBOARD -> STORYBOARD_APPROVED -> ASSETS -> RENDER -> QA -> REVISION -> FINAL_REVIEW -> PUBLISH_READY -> PUBLISHED -> ANALYZED`

Data Phase 1:

- SQLite lewat `sqlite3` bawaan Python.
- Tabel `projects`, `ideas`, `scripts`, `scores`, `events`.
- Artefak dan database di `jobs/studio/` yang sudah gitignored.

Phase berikutnya menambah `characters`, `character_versions`, `storyboards`, `scenes`, `assets`, `renders`, `qa_reports`, `revisions`, `costs`, `publications`, `analytics`.

## 6. Canva MCP untuk Canva Free

Terverifikasi dari dokumentasi resmi Canva:

- Remote MCP resmi, transport Streamable HTTP, endpoint dari blog Oktober 2026: `https://api.canva.com/connect/v1/mcp`.
- OAuth per pengguna. App dibuat di Developer Portal, lalu aktifkan Canva MCP.
- Semua plan bisa generate design, edit, search, export, comment, upload aset, `generate-image` 10 req/menit, `remove-background`, `separate-image-layers`.
- Pro ke atas: `resize-design`, autofill, brand kit, brand template.
- Export MP4 tersedia. Free memakai kualitas standar. Elemen premium bisa gagal dengan `license_required`.
- Canva Free punya AI allowance bulanan terbatas. Angka pastinya tidak dipublikasikan resmi.
- Daftar tool MCP tidak memuat image-to-video atau animasi.

Kesimpulan: Canva dipakai untuk cover, thumbnail, end card, dan template layout. Bukan renderer animasi dan bukan mesin image generation massal. Integrasi OpenCode berhasil pada 2026-12-11 dan sudah diuji dengan `search-designs`.

## 7. FFmpeg-only vs Remotion

| Kriteria | FFmpeg | Remotion |
|---|---|---|
| Instalasi | Sudah ada, nol dependensi baru | Butuh Node dan Chromium |
| Kekuatan | Potong, composite, caption, audio, transisi, cepat | Motion graphics berbasis React, presisi frame |
| Kelemahan | Filtergraph rumit untuk rigging | Render lebih lambat, debugging lebih berat |
| Lisensi | Sesuai build FFmpeg | Gratis untuk individu dan perusahaan maksimal 3 orang. Company license 25 dolar per seat per bulan atau 0,01 dolar per render dengan minimum 100 dolar per bulan |
| Kesiapan repo | Sudah terbukti | Belum terpasang |

Keputusan: FFmpeg dulu. Remotion diuji hanya setelah 10 video jadi dan motion graphics terbukti jadi hambatan.

## 8. Provider murah

| Kebutuhan | Provider | Biaya | Catatan |
|---|---|---|---|
| Teks dan agen | OpenCode DeepSeek V4.1 Flash | Sudah tersedia | Tidak perlu API baru |
| Teks fallback | Gemini 3.8 Flash | Free tier | Data free tier dipakai untuk perbaikan produk |
| Teks fallback | Groq GPT-OSS 120B | Free tier sekitar 30 RPM, 1.000 request/hari | Angka dari sumber sekunder, cek console |
| Gambar | Cloudflare Workers AI | 10.000 neuron/hari gratis | FLUX.1 schnell, kualitas perlu diuji |
| Gambar | Gemini Nano Banana 3 | 0,0336 dolar per gambar 1K | Tanpa free tier |
| TTS | Gemini 3.8 Flash TTS | Free tier, lalu 0,00225 dolar per 10 detik sampai 31 Desember 2026 | Mulai 2027 menjadi 0,0045 per 10 detik |
| TTS | ElevenLabs Starter | 6 dolar per bulan, 30k kredit, komersial | Tunda sampai pilot |
| Video | Gemini Omni 1.2 Flash | 0,07 dolar per detik 720p | Tanpa free tier |
| Video | Kling 4.0 lewat fal | 0,157 dolar per detik 720p, 0,235 per detik 1080p | Harga reseller, verifikasi sebelum top up |
| Musik | YouTube Audio Library, Pixabay, Freesound | Gratis dengan lisensi per aset | Jangan bakar musik ke video |

## 9. Estimasi biaya per video 60 detik

Asumsi: 10 scene, 12 gambar, 90 detik TTS, satu QA pass, satu revisi.

| Jalur | Estimasi |
|---|---|
| Gratis: Cloudflare, Gemini TTS free, LLM free, FFmpeg lokal | 0 dolar API, listrik sekitar 0,02 sampai 0,10 dolar |
| Lean: 12 gambar, TTS, LLM, QA, 2 hero image-to-video 5 detik 720p | sekitar 2,02 dolar |
| Lean tanpa video gen | sekitar 0,45 dolar |
| Standar 720p: 10 klip image-to-video 5 detik | sekitar 8,32 dolar |
| Standar 1080p | sekitar 12,22 dolar |
| Premium: gambar 2K, video 1080p, ElevenLabs | sekitar 12,45 dolar plus 6 dolar per bulan |

Tambahkan 20 sampai 30 persen untuk generasi gagal dan revisi. Video generation adalah biaya terbesar. MVP memakai still image, gerak kamera, dan puppet animation dari FFmpeg. Image-to-video hanya untuk hero shot.

## 10. Roadmap

| Phase | Isi | Gate |
|---|---|---|
| 0 | Audit dan keputusan | Dokumen ini |
| 1 | Creative Intelligence: SQLite, idea, script, score, approval, panel kantor | 3 ide, 3 naskah, skor, satu approval, tanpa biaya API |
| 2 | Character Studio: Character Bible, 2 sampai 3 karakter, matcher | Karakter konsisten di 5 prompt |
| 3 | Storyboard Studio: scene JSON, validator, tampilan | JSON valid dan disetujui |
| 4 | Production Engine: TTS, image, puppet renderer FFmpeg | Satu video 45 sampai 60 detik di bawah 1 dolar |
| 5 | QA dan Revision: teknis dan visual, maksimal dua putaran | Tiga cacat buatan terdeteksi dan diperbaiki |
| 6 | Distribution dan Analytics: judul, caption, cover, antrean, impor angka | Publish pack dan laporan 20 posting |

## 11. Risiko dan mitigasi

| Risiko | Mitigasi |
|---|---|
| Fokus bercabang antara klip dan animasi | Pipeline dipisah. GTA dibekukan sampai diminta |
| Karakter tidak konsisten | Puppet asset berlapis, Character Bible, QA visual |
| Biaya AI meledak | Free tier dulu, budget per video, cache, selective regen |
| Konten massal dan template | Premise baru per episode, review manusia, originalitas gate |
| Hak cipta dan suara | Karakter orisinal, musik berlisensi, tanpa suara figur publik |
| Canva Free terbatas | Canva hanya cover dan layout |
| Tanpa GPU | Model kecil, cloud free tier, render CPU |
| Rahasia bocor | Keyring atau env, izin shell diperbaiki, kunci scoped |
| Revisi tanpa akhir | Maksimal dua putaran, cost cap, eskalasi |
| Skor dianggap jaminan viral | Skor hanya alat bantu keputusan |
| Data free tier untuk training | Tier berbayar untuk materi sensitif |

## 12. Catatan Meta dan distribusi

Terverifikasi dari halaman resmi Meta:

- Facebook Content Monetization invite-only. Pendaftaran lewat interest form di Professional Dashboard.
- Indonesia ada di daftar country availability.
- Meta memprioritaskan konten orisinal dan menurunkan konten tidak orisinal.
- Reels minimal 10 detik. Views di bawah 5 detik tidak dihitung sebagai qualified view.
- Disclosure wajib untuk gambar atau video fotorealistis dan audio realistis. Kartun, digital art, dan animasi tidak wajib disclosure.
- Meta tetap bisa memberi label AI otomatis dari metadata C2PA, termasuk pada gambar kartun.

Konsekuensi:

- Setiap episode butuh premise dan twist baru, bukan template yang diganti nama.
- QA menyimpan bukti editing manusia: timing, sound design, pilihan shot, caption.
- Format 25 sampai 35 detik, hook menang sebelum detik ke-5.
- Upload native per platform, tanpa watermark platform lain.
- Sesekali behind-the-scenes sebagai bukti manusia.

## 13. Verifikasi audit

Perintah yang dijalankan:

```bash
python3 --version
node --version
ffmpeg -version
opencode --version
opencode mcp list
git status --short
git log --oneline -15
wc -l scripts/*.py
find agents -name '*.md' | wc -l
npm test --prefix kantor
```

Dokumen resmi yang dibaca:

- Canva MCP tools, access, blog Oktober 2026.
- Remotion license and pricing.
- Gemini API pricing.
- Cloudflare Workers AI pricing.
- ElevenLabs pricing.
- OpenCode MCP servers dan OAuth.
- Meta original creators, Creator Fast Track, AI labeling, country availability.

Belum diverifikasi:

- Kualitas dan konsistensi karakter dari Cloudflare FLUX.
- Batas rate limit nyata Gemini free tier dan Cloudflare per akun.
- Harga Kling dari halaman resmi Kling, karena halaman pricing tidak terbaca.
- Apakah app Canva Draft cukup untuk pemakaian jangka panjang tanpa publish.

## 14. Phase 1 saat ini

Phase 1 sedang dikerjakan:

- `studio/` package, SQLite, CLI, tes.
- 3 agen dan skill `studio-creative`.
- Panel studio read-only di `kantor/`.
- Ekspor `jobs/studio/studio.json`.

Spec: `docs/catatan/STUDIO-PHASE1-SPEC.md`.
