# Tinjauan keamanan: jub0t/concat

Tanggal: 2026-12-10. Metode: baca-saja lewat `gh api` (metadata, README, SECURITY.md, CODE_SIGNING.md, docs/MCP.md, daftar berkas, kontributor). Tidak ada biner yang diunduh atau dijalankan, dan kode sumber belum dibaca. Dikerjakan oleh sesi utama, bukan oleh peran `security-engineer`.

## Yang diperiksa

- Editor video Rust, AGPL-3.0, versi 0.2.14 (rilis 2026-12-09), sekitar 26 ribu bintang, aktif.
- Tanpa akun, tanpa watermark, berjalan lokal. Model AI diunduh sekali dari Settings.
- Server MCP bawaan (`concat --mcp`) dan JSON-RPC API.

## Yang aman

- Rilis dibangun GitHub Actions dari tag setelah tes lulus. Tiap rilis menyertakan `SHA256SUMS`.
- `SECURITY.md` ada, dengan jalur lapor privat.
- Jaringan hanya dipakai saat diminta (cek update, unduh model). Remote API mati secara bawaan.
- MCP bisa jalan `headless` tanpa jendela.

## Risiko

1. Batas tulis MCP adalah seluruh folder home pengguna. Tidak ada cara terdokumentasi untuk mempersempitnya, hanya memperlebar lewat `CONCAT_MCP_ROOTS`. Folder home berisi `~/.config/hyung-homies/telegram.env`.
2. Satu maintainer dominan: sekitar 1.656 dari kurang lebih 1.750 commit.
3. Pra-1.0. Hanya minor terbaru yang ditambal. Tiga rilis dalam tiga minggu, jadi MCP bisa berubah.
4. `SHA256SUMS` hanya membuktikan file utuh, bukan asli.
5. Windows belum code-signed (tidak berlaku, mesin ini Linux).
6. Repo memuat `.claude/skills`. Belum dibaca. Jangan clone ke tempat agen bekerja sebelum ditinjau.

## Putusan

Lolos bersyarat untuk uji coba manual lewat GUI di laptop, pada satu klip. Dasarnya dokumen resmi dan metadata repo, bukan pembacaan kode, jadi putusan ini belum menyatakan kodenya aman.

- Pasang dari GitHub Releases resmi, catat versinya, matikan auto-update.
- Jangan sambungkan MCP ke agensi sebelum ada isolasi (user OS terpisah atau container dengan folder kerja khusus).
- Tabel izin agensi harus diubah pemilik lebih dulu.
- Lisensi AGPL: dipakai sebagai alat tidak menulari kode agensi. Memodifikasi lalu menjalankannya sebagai layanan atau membagikannya mewajibkan membuka sumbernya.

## Belum diketahui

- Apakah ekspor jalan di server tanpa GPU.
- Isi `.claude/skills` di repo.
- Kualitas keluaran untuk footage POV sepeda (belum dicoba).
