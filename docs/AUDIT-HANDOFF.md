# Audit handoff

Tanggal audit: 2026-12-07
Commit yang diaudit: `26d00a6`
Sifat: analisis baca dan uji lokal. Tidak ada kode produksi yang diubah.

Dokumen ini untuk developer yang mengambil alih perbaikan. Isinya temuan yang sudah
diverifikasi, alasan tiap temuan, cara memperbaiki, dan cara membuktikan perbaikannya.

## Konteks repo

Plugin dan agensi klip GTA VI. Isi utama:

- `agents/`: 21 peran, format Claude Code.
- `skills/`: 19 skill, termasuk `agency` sebagai orkestrator.
- `scripts/`: 26 skrip pipeline, dari unduh sampai unggah.
- `kantor/`: app React kecil untuk kantor virtual.
- `keputusan/`: catatan keputusan bertanggal.
- `docs/catatan/`: riset dan review.

Runtime yang dipakai pemilik: OpenCode dan Claude Code, di macOS, tanpa Docker.

## Kondisi awal

Jalankan ini sebelum mengubah apa pun. Hasil di bawah adalah hasil nyata saat audit.

```bash
python3 -I scripts/gerbang.py --repo .
# 0 fail, exit 0

for s in biaya gerbang jadwal kantor laporan postcheck prediksi scoreboard telegram_bot unggah; do
  python3 -I scripts/$s.py --selftest || echo "FAIL $s"
done
# semua lulus

python3 -I scripts/telegram_bridge.py selftest
# selftest ok

claude plugin validate .claude-plugin/plugin.json
# GAGAL, exit 1, tiga file frontmatter rusak
```

Selftest lulus bukan bukti alur jaringan, render video, atau unggah. Ketiganya belum
pernah diuji ujung ke ujung pada video asli.

## P0: blocker

### 1. Validasi plugin gagal

`claude plugin validate .claude-plugin/plugin.json` keluar dengan kode 1. Tiga berkas
gagal parse frontmatter:

- `skills/twitch-reaction/SKILL.md:3`
- `agents/cto.md:3`
- `agents/cmo.md:3`

Penyebab: nilai `description` memuat `": "` tanpa tanda kutip. Contoh pada `agents/cto.md`:
`aman: ffmpeg`, dan pada `agents/cmo.md`: `pertumbuhan: lajur konten`. Saat runtime, skill
dan agen itu termuat tanpa metadata, sehingga tidak bisa dipicu.

Perbaikan: bungkus seluruh nilai `description` dengan tanda kutip. Sudah diuji pada salinan
repo, validasi lulus setelah diubah.

Selesai kalau: perintah validasi lulus untuk `plugin.json` dan `marketplace.json`.

### 2. Gerbang hak bisa dilewati

`scripts/jadwal.py:43-53` hanya menolak `hak` yang kosong atau mengandung `tahan`.
`scripts/unggah.py` memeriksa ulang `check.py` dan `postcheck.py`, tetapi tidak memeriksa
`hak` maupun veto `creator-relations` dan `creative-director` sebelum publish.

Kontrak yang seharusnya ditegakkan ada di `keputusan/2026-11-25-posting-otomatis.md:11-15`:
klip hanya terbit kalau `check.py` PASS, `postcheck.py` lulus, hak bersih, dan tidak ada veto.

Dampak: baris antrean yang diedit langsung, tanpa hak bersih atau tanpa catatan veto, tetap
bisa diunggah ke akun nyata.

Perbaikan: validasi ulang hak dan veto di `unggah.py` tepat sebelum panggilan kirim. Tolak
kalau bukti tidak lengkap. Jangan percaya isi antrean saja.

Selesai kalau: ada test yang membuktikan baris antrean dengan hak kosong atau veto aktif
tidak pernah sampai ke panggilan jaringan.

### 3. Gerbang caption tidak memeriksa caption

`scripts/jadwal.py:61-70` mengirim klip dan campaign ke `check.py`, tetapi caption hanya
dikirim ke `postcheck.py`. Akibatnya hashtag dan mention wajib kampanye tidak pernah
diperiksa. `campaigns.md:45` mewajibkan `#dasgasdom3` untuk kampanye Dasgasd3m x RUCKUS.
Klip tanpa tag tetap masuk antrean, dan pembayaran kampanye bisa hangus.

Perbaikan: teruskan caption ke `check.py`, atau pindahkan pemeriksaan hashtag dan mention
ke jalur antrean. `postcheck.py` juga perlu mewajibkan baris kredit, bukan hanya memeriksa
kalau barisnya ada (`scripts/postcheck.py:43-44`).

Selesai kalau: kampanye dengan hashtag wajib menolak klip yang captionnya tidak memuat
hashtag itu.

### 4. Unggah tidak idempoten

`scripts/unggah.py:139` menyimpan status hanya di akhir loop. Kalau proses mati setelah
platform menerima video tetapi sebelum status tersimpan, klip kembali berstatus `antre` dan
terkirim lagi pada jalan berikutnya. Tidak ada lock, jadi dua proses bisa membaca antrean
yang sama dan mengunggah ganda.

`scripts/jadwal.py:37` juga menulis seluruh berkas dengan `write_text`, bukan tulis atomik.
Pembaca bisa melihat berkas yang terpotong saat proses mati di tengah penulisan.

Perbaikan: klaim item dengan status `in-progress` sebelum panggilan jaringan, simpan ID
operasi dari platform, tambahkan lock berkas, dan tulis lewat berkas sementara lalu
`os.replace`.

Selesai kalau: test dengan API tiruan menunjukkan crash di tengah tidak menghasilkan
kiriman kedua.

### 5. Skema scoreboard bentrok

`scripts/scoreboard.py:18` memakai 14 kolom. `skills/setup/SKILL.md:37` mengajari pengguna
membuat `scoreboard.csv` dengan 19 kolom. `scripts/scoreboard.py:33` menulis ulang header
dengan `COLS` miliknya, sehingga `scoreboard.py add` pertama membuang `time`, `format`,
`credit`, `test_name`, dan kolom lain di luar daftar.

`skills/playbook/references/playbook.md:255` mengulang header yang salah itu.

Perbaikan: satu sumber skema. Hapus header dari dokumen, buat berkas lewat
`scoreboard.py`. Tambahkan selftest yang membandingkan header nyata dengan `COLS`.

Selesai kalau: berkas yang dibuat mengikuti panduan `setup` masih utuh setelah satu kali
`scoreboard.py add`.

### 6. Pre-roll 22 detik

`scripts/moments.py:169` memakai `s0 = p - 0.55 * a.max`. Nilai default `a.max` adalah 40
(`scripts/moments.py:128`), jadi klip mulai sekitar 22 detik sebelum puncak momen. Aturan
retensi repo sendiri menuntut payoff di 3 detik pertama.

Perbaikan: `s0 = max(0, p - 3)`, panjang target 18 sampai 25 detik, akhir klip di-snap ke
kata terakhir sebelum puncak berikutnya, bukan `+0.6` detik setelahnya.

Selesai kalau: klip hasil `moments.py` pada video uji menaruh puncak di 3 detik pertama.

### 7. Tidak ada QC visual

`scripts/check.py:65-80` hanya membaca metadata: resolusi, fps, keberadaan audio, durasi,
dan kata terlarang. Frame hitam, wajah terpotong, caption menutupi muka, dan hook tertutup
UI platform semuanya lolos PASS.

Tidak ada satu titik pun di pipeline yang menjawab "apakah klip ini layak ditonton".

Perbaikan minimum:

- `moments.py` menulis contact sheet satu frame per detik ke `jobs/<id>/sheet.jpg`.
- `check.py` menulis `qc.jpg` berisi frame 0, 1, 2, dan tengah.
- Keputusan tetap di manusia, tetapi dari satu gambar, bukan menonton 40 detik.

Selesai kalau: satu klip nyata menghasilkan `qc.jpg` yang bisa dipakai memutuskan layak atau
tidak.

### 8. Rahasia bisa dibaca lewat shell

`opencode.json:7-11` mengizinkan `shell: *`. Larangan `read` pada `~/.config/hyung-homies/**`
dan `~/.ssh/**` di `opencode.json:17-31` jadi tidak berarti, karena `cat
~/.config/hyung-homies/telegram.env` lolos lewat shell.

Perbaikan: batasi shell, atau pakai kunci `external_directory` untuk membatasi akses di luar
repo. Uji dengan satu perintah yang seharusnya ditolak, jangan diasumsikan.

Selesai kalau: perintah baca berkas rahasia ditolak pada uji langsung.

## P1: penting

- `scripts/harian.py:48` memberi label `views72` pada `c[4]`, padahal `c[4]` adalah
  `views_12h` menurut `scripts/scoreboard.py:18`. Baris tanpa views 12 jam juga dibuang diam
  diam di `scripts/harian.py:36`. Pakai `csv.DictReader` dan baca `views_72h`.
- A/B hook mustahil. `scripts/cut.py:264,275` selalu menulis `clip_<n>.mp4`, jadi render
  kedua menimpa yang pertama. Tambah `--variant` dan kolom varian di `scoreboard.py`.
- `scripts/payouts.py:49-54` menjumlahkan semua status tanpa filter `paid`, melanggar
  `skills/agency/references/aturan-agensi.md:52-59`. Pisahkan total `paid` dari estimasi.
- `skills/hook-writer/tools/hookscore.py:208-228` menghukum hook orang ketiga. Contoh "When
  the cops chase the wrong player" mendapat skor sekitar 52. Jadikan skor sebagai lantai,
  bukan penentu pemenang.
- `scripts/unggah.py:54-64` mengirim token ke `upload_url` dari respons API tanpa allowlist
  host. Wajibkan HTTPS dan host Meta resmi. Periksa juga permission `meta.env`, karena
  `scripts/telegram_bot.py:35-45` sudah melakukannya untuk konfigurasi Telegram.
- Manifest menulis "17 agen" di `.claude-plugin/plugin.json` dan
  `.claude-plugin/marketplace.json`, sedangkan isinya 21. `skills/agency/SKILL.md:3`
  menulis "10 agen".
- `opencode.json:52` mengunci path tokensave ke `/home/herbayulet/.local/bin/tokensave`.
  Di macOS, MCP ini mati tanpa pesan jelas.
- `.opencode/` di `.gitignore`, jadi clone baru tidak punya agen sampai
  `python3 -I scripts/opencode_agents.py` dijalankan. Belum ada `docs/INSTALASI.md`.
- `scripts/opencode_agents.py:57-65` menghapus semua `*.md` di folder `--out` yang tidak
  cocok dengan nama agen. Batasi ke `.opencode/agents`.
- `scripts/common.py:16-21` tidak memberi timeout pada `subprocess.run`, termasuk unduhan
  `yt-dlp`. Satu proses macet menggantung seluruh pipeline.
- `scripts/check.py:16-29` memberi PASS dengan aturan default kalau berkas kampanye tidak
  ada. Untuk jalur kampanye, ubah jadi fail-closed.
- Tidak ada CI. `deploy/pre-push` adalah hook lokal yang harus dipasang manual, jadi clone
  baru tidak punya gerbang apa pun. Tidak ada tag dan changelog.

## P2: test dan dokumen

Test perilaku minimum, urut dampak:

1. `check.py` PASS dan FAIL, termasuk durasi tepat di batas, campaign hilang, dan exit code.
2. `jadwal.py` gerbang ke penulisan antrean: gagal satu gerbang berarti antrean tidak
   berubah.
3. `unggah.py` dengan API tiruan: batas harian, platform tidak didukung, kegagalan satu
   item, dan retry aman.
4. `payouts.py` dan `scoreboard.py`: baca tulis CSV, CSV lama, duplikasi, aturan `paid`.
5. `gerbang.py` dan manifest: repo uji berisi rahasia harus ditolak.

CI minimum: `python3 -I scripts/gerbang.py --repo .`, seluruh selftest,
`npm ci --prefix kantor && npm test && npm run build`, dan `claude plugin validate --strict`.

Dokumen yang perlu disamakan:

- `README-AGENSI.md:13` masih menyatakan `ffmpeg` belum terpasang. Sudah basi.
- Aturan posting bertentangan. `AGENTS.md:52`, `skills/agency/references/aturan-agensi.md:13`,
  dan `tabel-izin.md:26` menyatakan tidak ada upload otomatis, sedangkan
  `scripts/unggah.py:63` benar benar publish ke Graph API. Pilih satu kebenaran.

## Batas kerja

Berkas berikut terlarang diubah oleh agen, hanya pemilik yang boleh mengubah. Daftarnya ada
di `skills/agency/references/alur-perubahan-kode.md`:

- `agents/*.md`
- `skills/agency/references/**`
- `skills/agency/SKILL.md`
- `scripts/gerbang.py`
- `deploy/**`
- `.gitignore`

Aturan push: hanya cabang `auto/*`, setelah `python3 -I scripts/gerbang.py` lulus dan pemilik
menyetujui lewat Telegram. Merge ke `main` manual.

## Definisi selesai

1. `claude plugin validate` lulus untuk manifest plugin dan marketplace.
2. Semua selftest lulus dan `gerbang.py --repo .` menghasilkan 0 fail.
3. Delapan P0 punya test perilaku, kecuali item yang memang butuh platform nyata.
4. `unggah.py` diuji dengan API tiruan: crash di tengah tidak menghasilkan kiriman ganda.
5. `jadwal.py` menolak klip tanpa hak bersih, tanpa veto aktif, dan tanpa hashtag wajib.
6. Satu klip nyata dirender ujung ke ujung, dan `qc.jpg` menunjukkan frame yang layak tayang.

## Belum diverifikasi

- Alur jaringan: Twitch, Kick, YouTube, Graph API Facebook, dan Telegram.
- Jalur `--cam auto` (deteksi wajah) pada VOD streamer asli.
- Apakah Claude Code memuat folder `agents/` tanpa kunci `agents` di `plugin.json`.
- `docs/catatan/REVIEW.md` adalah review statis repo asal, tanpa eksekusi kode.
