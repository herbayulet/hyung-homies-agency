# Alur perubahan kode otomatis

Pemilik mengizinkan agen mendorong perubahan ke repo ini saja (2026-11-20), dengan syarat tim teknis terpisah memeriksa. Pembaruan 2026-11-20: setiap push perlu persetujuan pemilik lewat bot Telegram (tombol atau balasan "oke"). Gabung ke `main` memakai tombol terpisah. Detail pemasangan ada di `deploy/telegram-setup.md`.

## Siapa berbuat apa

| Peran | Tugas | Boleh veto |
|---|---|---|
| `software-engineer` | menulis perubahan di cabang `auto/*` | tidak |
| `qa-engineer` | gerbang, tes, regresi, uji klip | ya |
| `security-engineer` | rahasia, dependensi, hook dan skill, data pribadi | ya |
| `code-reviewer` | peninjauan sebagai pihak ketiga | ya |
| `devops-engineer` | menjalankan push dari mesin yang memegang deploy key | tidak |
| `cto` | memutuskan bila ada konflik, bukan menimpa veto | tidak |

Pemisah wajib: yang menulis tidak meninjau, tidak menguji, tidak memeriksa keamanan, dan tidak mendorong.

## Urutan

1. `data-analyst` atau `cmo` menulis usulan dengan data (angka dari `scoreboard.csv`, bukan firasat).
2. `software-engineer` membuat cabang `auto/<tanggal>-<slug>`, mengubah seminimal mungkin, menjalankan `scripts/gerbang.py`.
3. `qa-engineer`, `security-engineer`, `code-reviewer` menulis `usulan/<slug>.{qa,sec,review}.md`.
4. Ketiganya LOLOS atau SETUJU: `devops-engineer` menjalankan `telegram_bot.py kirim --branch auto/<slug>`. Bot mengirim laporan dengan tombol Setuju dan Tolak. Hanya setelah pemilik menyetujui, bot memeriksa cabang tidak berubah, gerbang lulus, lalu push dan buka PR.
5. Penggabungan ke `main` hanya lewat tombol Gabung terpisah milik pemilik. Tidak ada agen yang menggabungkan, dan balasan "oke" tidak pernah menggabungkan.

## Jenis perubahan yang boleh otomatis

Penyetelan yang didorong data: bobot rubrik `post-pack` (hanya setelah 20 posting), daftar kata mood di `moments.py`, kueri tren, ambang pemicu bangun, perbaikan galat skrip. Perubahan struktur atau fitur baru berupa usulan, dikerjakan setelah pemilik menyetujui di `keputusan/`.

## Berkas terlarang untuk perubahan otomatis (butuh izin pemilik)

- `skills/agency/references/aturan-agensi.md`, `tabel-izin.md`, `serah-terima.md`, dan berkas ini
- `agents/*.md` dan `skills/agency/SKILL.md` (isinya menentukan veto, gerbang, dan urutan kerja)
- `scripts/gerbang.py` dan `deploy/`
- `.gitignore`, `.github/`, `LICENSE`, `NOTICE.md`
- manifest plugin (`.claude-plugin/`)
- apa pun yang menyangkut kunci, token, atau akses

Aturan yang mengatur agen tidak boleh diubah oleh agen.

## Batas akses GitHub

- Hanya repo ini, lewat `gh` dengan token granular satu repo (Contents dan Pull requests read-write, masa berlaku 30 sampai 90 hari). Bukan login browser, bukan token akun penuh.
- Token dimasukkan pemilik sendiri di terminalnya. Tidak pernah ada di repo, balasan agen, atau log. Token bot Telegram ada di berkas konfigurasi izin 600 di luar repo.
- Push dilakukan lewat hook `deploy/pre-push` yang menolak push ke `main`. Token GitHub tidak membedakan cabang, jadi penjagaan ini ada di sisi lokal.
- Mencabut akses: hapus token di pengaturan GitHub. Berlaku seketika.

## Kalau tren berubah dan kode perlu berubah

Perubahan kode tidak boleh bergantung pada satu hari data. Syarat minimal sebelum usulan diajukan: pola yang sama terlihat di sedikitnya 7 hari, atau 20 posting untuk bobot rubrik. Di bawah itu, catat sebagai pengamatan saja.
