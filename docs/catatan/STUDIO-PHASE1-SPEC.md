# Studio Phase 1 spec

Tanggal: 2026-12-11. Status: disetujui pemilik. Scope: creative intelligence dan panel baca di kantor.

## Batas

- Repo: `~/learn/hyung-homies-agency/source`.
- GTA dan sepeda dibekukan. Jangan mengubah `skills/agency`, `scripts/moments.py`, `scripts/cut.py`, atau `scripts/edit_pov.py`.
- Tidak ada image generation, TTS, video, publish, atau panggilan API berbayar di Phase 1.
- Bahasa teks publik: Inggris. Catatan internal: Indonesia.
- Semua perubahan status butuh manusia. Agen tidak boleh approve.

## Paket

```
studio/
  __init__.py
  __main__.py
  cli.py
  db.py
  export.py
tests/
  test_studio.py
```

Python 3.12 stdlib saja. Tanpa dependensi baru.

## Database

Default: `jobs/studio/studio.db`. Override global `--db` atau env `STUDIO_DB`.
`jobs/` sudah gitignored, jadi database dan artefak tidak masuk repo.

Tabel:

- `projects(id, slug UNIQUE, title, language, status, created_at)`
- `ideas(id, project_id, title, hook, premise, audience, value, difficulty, source_notes, status, created_at, updated_at)`
- `scripts(id, idea_id, title, version, body_json, duration_sec, status, created_at, updated_at)`
- `scores(id, script_id, rubric_json, total, notes, created_at)`
- `events(id, entity_type, entity_id, action, actor, note, created_at)`

Status:

- Idea: `draft`, `approved`, `rejected`.
- Script: `draft`, `scored`, `approved`, `rejected`.

Aturan:

- `score add` mengubah script `draft` menjadi `scored`. Script yang sudah `approved` atau `rejected` tidak berubah.
- `script approve` ditolak kalau belum punya skor.
- `script approve` juga mengubah idea induk menjadi `approved`.
- `reject` wajib `--note`.
- Setiap mutasi menulis satu baris `events`.
- `PRAGMA foreign_keys=ON`.

## CLI

Global: `--db PATH`.

```
python3 -m studio init
python3 -m studio project add --slug hyung-homies --title "Hyung Homies" [--language en]
python3 -m studio project list
python3 -m studio idea add --project 1 --json jobs/studio/in/idea.json
python3 -m studio idea list [--status draft]
python3 -m studio idea show 1
python3 -m studio idea approve 1 --note "..."
python3 -m studio idea reject 1 --note "..."
python3 -m studio script add --idea 1 --json jobs/studio/in/script.json
python3 -m studio script list [--status draft]
python3 -m studio script show 1
python3 -m studio script approve 1 --note "..."
python3 -m studio script reject 1 --note "..."
python3 -m studio score add --script 1 --json jobs/studio/in/score.json
python3 -m studio score list [--script 1]
python3 -m studio export [--out jobs/studio/studio.json]
python3 -m studio selftest
```

Semua perintah print JSON ke stdout. Error ke stderr, exit 1.
`--json` membaca objek JSON. Field yang tidak dikenal ditolak.

## Skema JSON

Idea:

```json
{
  "title": "The Last Honest Queue",
  "hook": "Everyone in this queue is lying about one thing.",
  "premise": "A man joins a queue that turns out to be a trial for liars.",
  "audience": "English-speaking short-form viewers, 18-34",
  "value": "Small lies compound faster than people admit.",
  "difficulty": "medium",
  "source_notes": "Original premise. No reference creator."
}
```

Script:

```json
{
  "title": "The Last Honest Queue",
  "duration_sec": 30,
  "body": {
    "logline": "A man lies to skip a queue and ends up judging himself.",
    "scenes": [
      {
        "n": 1,
        "duration_sec": 4,
        "location": "Night bus stop",
        "action": "Two men stand in a queue that goes nowhere.",
        "dialogue": [{"character": "Budi", "line": "This is the line for the 9:15."}],
        "camera": "Wide, static",
        "sfx": "Rain on metal"
      }
    ],
    "ending": "He admits the lie and the queue moves."
  }
}
```

Score:

```json
{
  "rubric": {
    "hook": 8,
    "entertainment": 8,
    "originality": 9,
    "clarity": 8,
    "comedy": 8,
    "emotion": 7,
    "retention": 8,
    "shareability": 8,
    "feasibility": 9,
    "originality_risk": 8
  },
  "notes": "Kekuatan: twist jelas. Kelemahan: scene 2 lambat. Perbaikan: potong 3 detik. Skor bukan jaminan viral."
}
```

Aturan skor:

- Sepuluh kriteria, integer 1 sampai 10.
- `originality_risk`: 10 berarti risiko rendah.
- `total` = jumlah sepuluh kriteria, 10 sampai 100.
- `notes` wajib memuat kekuatan, kelemahan, dan saran perbaikan.

## Export untuk kantor

`python3 -m studio export` menulis:

```json
{
  "generated_at": "2026-12-11T12:00:00Z",
  "project": {"slug": "hyung-homies", "title": "Hyung Homies"},
  "ideas": [],
  "scripts": [],
  "scores": [],
  "events": []
}
```

`scripts/kantor.py` menambah endpoint `GET /studio.json`:

- Host check tetap sama seperti `/status.json`.
- Baca `jobs/studio/studio.json`.
- Kalau tidak ada, balas payload kosong dengan `generated_at: null`.
- `Cache-Control: no-store`.

## Kantor

- `kantor/src/Studio.jsx`: panel overlay read-only. Fetch `/studio.json` setiap 5 detik. Tampilkan jumlah idea, script, skor, dan daftar terbaru dengan status.
- `kantor/src/studio.js`: fungsi murni `summarize(payload)` untuk merapikan data dan `emptyPayload()`.
- `kantor/src/studio.test.js`: test `summarize` dan payload kosong.
- `Office.jsx`: tombol `Studio` di panel kiri atas untuk membuka panel. `Esc` menutup panel.
- `package.json`: test script ikut menjalankan `studio.test.js`.
- Tanpa tombol approve di UI Phase 1. Approve lewat CLI.

## Agen dan skill

- `agents/idea-researcher.md`: tools `Read, Write, Grep, Glob, WebSearch, WebFetch`. Menulis idea JSON. Tidak menjalankan CLI.
- `agents/script-writer.md`: tools `Read, Write, Grep, Glob`. Menulis script JSON. Tidak menjalankan CLI.
- `agents/story-analyst.md`: tools `Read, Write, Grep, Glob`. Gerbang skor. Menulis score JSON. Tidak pernah approve.
- Subagen tidak punya `Bash`. Hanya orchestrator dan pemilik yang menjalankan CLI, termasuk approve.
- Orchestrator menulis ide atau naskah ke JSON dengan `studio show`, lalu memberi path itu ke subagen. Subagen membacanya dengan `Read`.
- `skills/studio-creative/SKILL.md`: alur 5 ide, pilih 1, 3 naskah alternatif, skor semua, manusia approve, export.
- Semua agen baca `skills/studio-creative/SKILL.md` dan `docs/catatan/STUDIO-PHASE1-SPEC.md`.

## Non-goals

- Tidak ada karakter, storyboard, aset, render, QA video, publish, analitik.
- Tidak ada perubahan pada pipeline GTA.
- Tidak ada UI write.
- Tidak ada migration database di luar Phase 1.

## Verifikasi

```
python3 -m studio selftest
python3 -m unittest discover -s tests -v
python3 -I scripts/gerbang.py --repo .
npm test --prefix kantor
npm run build --prefix kantor
python3 scripts/kantor.py --selftest
```

Uji manual:

```
python3 -m studio init
python3 -m studio project add --slug demo --title "Demo"
python3 -m studio idea add --project 1 --json <idea.json>
python3 -m studio script add --idea 1 --json <script.json>
python3 -m studio score add --script 1 --json <score.json>
python3 -m studio script approve 1 --note "setuju"
python3 -m studio export
python3 scripts/kantor.py serve
```

Panel studio harus menampilkan data itu di `http://127.0.0.1:8765`.
