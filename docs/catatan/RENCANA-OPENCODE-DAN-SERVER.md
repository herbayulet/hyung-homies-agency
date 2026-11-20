# Rencana OpenCode dan server

Tanggal: 2026-11-20. Sumber: hasil pencarian web hari ini, belum diverifikasi ke halaman resmi. Harga dan skor berubah cepat, cek ulang sebelum membeli atau memilih model. Sebagian besar skor benchmark dilaporkan oleh vendor sendiri.

## 1. Server: Niagahoster vs Rumahweb

Kebutuhan agensi: kantor virtual Node (ringan), skrip Python, ffmpeg (CPU berat saat memotong), faster-whisper di CPU (butuh RAM), kompilasi `better-sqlite3` saat install.

| | Niagahoster KVM 1 | Niagahoster KVM 2 | Rumahweb M | Rumahweb L |
|---|---|---|---|---|
| vCPU, RAM | 1, 4 GB | 2, 8 GB | 1, 2 GB | 2, 4 GB |
| Disk | 50 GB NVMe | tidak disebut di hasil | 40 GB SSD | 80 GB SSD |
| Harga/bulan (hasil pencarian) | Rp84.900 | Rp115.900 | Rp120.000 | Rp245.000 (promo ±Rp122.500) |

Catatan harga: sumber untuk Niagahoster tidak seragam (KVM 1 tertulis Rp82.900 sampai Rp84.900). Harga biasanya promo untuk periode pertama, tanyakan harga perpanjangan. Rumahweb tidak menyebut NVMe untuk VPS KVM-nya.

**Rekomendasi: Niagahoster KVM 2 (Rp115.900) kalau mau mengolah video di server. KVM 1 (Rp84.900) kalau server hanya menjalankan kantor virtual dan pengecekan tren.**
- Per rupiah, Niagahoster memberi RAM dua kali lipat dari Rumahweb di harga yang mirip.
- 2 GB RAM (Rumahweb M) terlalu kecil untuk kompilasi dan transkripsi. 4 GB (KVM 1) cukup untuk kantor dan skrip tren, tapi satu vCPU membuat ffmpeg lambat.
- Angka Rp105.000 yang kamu ingat paling dekat dengan paket Niagahoster promo. Cek di halaman resmi paket mana itu.

**Sekarang: jangan beli dulu.** Masih tahap pengembangan, jalankan di laptop. Beli setelah alur penuh teruji di laptop dan kamu tahu berapa RAM dan CPU yang sebenarnya terpakai.

## 2. Pindah ke OpenCode (mulai 25 November)

Yang saya tahu dari dokumentasi OpenCode (ringkasan pencarian):
- Model ditulis `provider/model-id`. Kunci disimpan dengan `opencode auth login`. Daftar model: `opencode models`.
- Tiap agen bisa punya model sendiri, lewat kunci `agent` di `opencode.json` atau berkas markdown di `.opencode/agents/`, dengan `model:` di frontmatter. Agen tanpa model memakai model agen utama yang memanggilnya.
- `small_model` dipakai untuk tugas ringan seperti membuat judul sesi.
- Format agen OpenCode mirip tapi **tidak sama** dengan format Claude Code. Frontmatter kita (`tools: Read, Write, ...`) perlu diterjemahkan, dan nama alat berbeda. Saya akan menulis skrip konversi kecil saat kamu sudah punya OpenCode terpasang, supaya bisa diuji nyata.

**Dua hal yang belum saya ketahui dan perlu dicek 25 November:**
1. Kantor virtual (Claude-Office) bergantung pada hook Claude Code. OpenCode punya sistem plugin sendiri, dan repo itu menyebut `opencode-plugin.js` di folder `hooks`. Saya belum membacanya. Kemungkinan kantor tetap bisa dipakai, tapi belum terbukti.
2. Model apa saja yang tersedia di penyedia OpenCode-mu pada hari itu. Jalankan `opencode models` dan tempel hasilnya, lalu penugasan di bawah saya sesuaikan.

## 3. Penugasan model per peran (usulan awal)

Dasar dari hasil pencarian hari ini (DeepSeek V4 dan V4.1 Flash, Qwen 3.7 dan 3.8 Flash, Qwen3 Coder Next, Qwen 3.8 Max):
- DeepSeek V4 Flash unggul di benchmark coding dan agen (misalnya SWE-bench Verified 79,0% menurut vendor), dengan harga rendah (tertulis $0,14 masuk dan $0,28 keluar per sejuta token di sumber lama, $0,30 dan $1,20 pada jam sibuk menurut sumber lain). Boros token keluaran.
- Qwen Flash varian lebih murah di harga per token, dan sedikit unggul di satu benchmark penalaran (GPQA). Qwen Max jauh lebih mahal.
- Harga tiap sumber berbeda. Jangan memakai angka di atas untuk anggaran, ambil dari halaman penyedia yang kamu pakai.

| Tingkat | Model usulan | Peran | Alasan |
|---|---|---|---|
| Berat (jarang dipanggil) | model terbaik yang tersedia, uji dulu (Qwen Max atau setara) | `ceo`, `brand-strategist`, `account-director` | Keputusan dan strategi, volume rendah, kesalahan mahal |
| Menengah, kode dan alat | DeepSeek V4/V4.1 Flash | `pipeline-engineer`, `devops-engineer`, `cto`, `video-editor` | Kuat di tugas agen dan kode, murah |
| Menengah, tulisan | uji dua kandidat: Qwen Flash dan DeepSeek Flash | `copywriter`, `seo-specialist`, `creative-director` | Kualitas teks paling sulit diukur lewat benchmark. Uji buta dengan `postcheck.py` dan bacaan sendiri |
| Ringan dan murah | Qwen Flash varian termurah | `producer`, `social-media-specialist`, `account-manager`, `data-analyst` (hitungan), `cfo` | Tugas rutin, format tetap, kebanyakan membaca berkas |
| `small_model` | Qwen Flash termurah | judul sesi, ringkasan pendek | Tidak perlu kecerdasan |

**Cara menguji sebelum mengunci:** ambil satu klip yang sama, jalankan `copywriter` dengan tiap model kandidat, jalankan `postcheck.py`, lalu pilih sendiri hook mana yang paling manusiawi dan spesifik. Tulisan yang lolos benchmark belum tentu lolos antislop.

## 4. Yang perlu diketahui tentang pergantian ini

- Skor tinggi di benchmark kode tidak menjamin tulisan hook yang bagus.
- Model murah sering lebih boros token keluaran. Biaya sebenarnya = harga per token x jumlah token, bukan harga per token saja. `biaya.py` mencatat angka nyata supaya `cfo` melaporkan biaya sebenarnya.
- Selama masa pengembangan sampai 25 November, saya (Claude) yang mengerjakan. Berkas agen yang saya tulis ditandai sebagai format Claude Code dan akan dikonversi.
- Data (transkrip, nama kreator) dikirim ke penyedia model yang kamu pilih. Baca kebijakan data penyedianya sebelum mengirim apa pun yang bersifat pribadi.

## 5. Kantor virtual di OpenCode (hasil baca kode, 2026-11-20)

Dibaca: `hooks/opencode-plugin.js` dan `server/tools/opencode.js` dari Claude-Office commit `ff2b52f`. Keduanya bersih (loopback saja, input dipotong, tanpa `eval` atau shell). README Claude-Office menandai integrasi OpenCode sebagai eksperimental, dan kode penerjemahnya menulis "Not yet checked against a live session".

Yang tampil: sesi utama, subagen (sesi anak) sebagai pekerja di sesi induk, status tool, dan tangan terangkat saat izin diminta.

Batasan: setiap subagen diberi nama tetap `OpenCode agent` dengan peran `general-purpose`. Nama peran kita (`copywriter`, `producer`, dan lainnya) tidak tampil.

Butir uji 25 November:
1. Pasang plugin kantor: `npm run install-hooks -- --tool opencode`. Ini menulis ke `~/.config/opencode/plugins/`, jadi hanya dengan persetujuanmu.
2. Jalankan satu tugas dengan satu subagen, lihat event aslinya, lalu pastikan apakah judul sesi anak (`info.title`) memuat nama peran.
3. Kalau perlu, buat patch kecil di repo kita (bukan menimpa kode W17ant) supaya nama dan peran diambil dari judul sesi anak. Beri atribusi MIT ke W17ant.
4. Tulis hasil uji ke `keputusan/`.
