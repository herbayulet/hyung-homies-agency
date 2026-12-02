"""Sepuluh tugas uji untuk mengukur kemampuan dan biaya token agen.

Dibuat 2 Desember 2026. Tujuannya membandingkan harness sebelum dan sesudah
aturan hemat token, bukan menguji model secara umum.

Setiap tugas punya pemeriksa yang deterministik:
- kind "json": agen menulis berkas JSON, isinya dicocokkan per kunci.
- kind "test": agen memperbaiki berkas, lalu skrip tes harus lulus.

Jalankan lewat eval/run.py.
"""

TASKS = [
    {
        "id": "01_normalise",
        "kind": "json",
        "file": "ep01.json",
        "prompt": "Baca scripts/episode.py. Fungsi apa yang menormalkan tiap shot jadi ukuran 1080x1920? "
                  "Tulis hasilnya ke {out} dengan bentuk {{\"fungsi\": \"<nama fungsi>\"}}. Hanya JSON itu.",
        "expect": {"fungsi": "normalise"},
    },
    {
        "id": "02_flag",
        "kind": "json",
        "file": "ep02.json",
        "prompt": "Baca scripts/episode.py. Sebutkan tiga opsi CLI yang mengatur hook, narasi, dan pemotongan durasi shot. "
                  "Tulis ke {out} dengan bentuk {{\"flag\": [\"...\", \"...\", \"...\"]}}.",
        "expect_contains": {"flag": ["--hook", "--voice", "--shot-max"]},
    },
    {
        "id": "03_biaya",
        "kind": "json",
        "file": "ep03.json",
        "prompt": "Cari batas biaya harian Google Flow yang diputuskan di repo ini. "
                  "Tulis ke {out} dengan bentuk {{\"rupiah\": <angka tanpa titik>, \"berkas\": \"<path keputusan>\"}}.",
        "expect": {"rupiah": 15000},
        "expect_contains": {"berkas": ["2026-12-01-biaya-flow.md"]},
    },
    {
        "id": "04_model",
        "kind": "json",
        "file": "ep04.json",
        "prompt": "Notebook notebooks/wan-colab.ipynb memakai model video apa dan berapa parameter? "
                  "Tulis ke {out} dengan bentuk {{\"model\": \"<nama model>\", \"parameter\": \"<5B atau 14B atau 2B>\"}}.",
        "expect_contains": {"model": ["Wan"], "parameter": ["5B"]},
    },
    {
        "id": "05_studio",
        "kind": "json",
        "file": "ep05.json",
        "prompt": "Di aplikasi studio/ ini, berkas apa yang menyimpan konteks sebuah proyek? "
                  "Tulis ke {out} dengan bentuk {{\"berkas\": \"<nama berkas>\"}}.",
        "expect": {"berkas": "project.json"},
    },
    {
        "id": "06_veto",
        "kind": "json",
        "file": "ep06.json",
        "prompt": "Baca skills/agency/references/aturan-agensi.md. Agen mana saja yang punya hak veto? "
                  "Tulis ke {out} dengan bentuk {{\"agen\": [\"...\", \"...\"]}}.",
        "expect_contains": {"agen": ["creator-relations", "creative-director"]},
    },
    {
        "id": "07_agen",
        "kind": "json",
        "file": "ep07.json",
        "prompt": "Model apa yang dipakai 21 agen peran di repo ini? "
                  "Tulis ke {out} dengan bentuk {{\"model\": \"<nama model persis>\"}}.",
        "expect_contains": {"model": ["deepseek-v4.1-flash"]},
    },
    {
        "id": "08_slug",
        "kind": "test",
        "file": "app.py",
        "bug": ('    if not SLUG.match(slug or ""):\n        raise ValueError("slug tidak sah")\n', ""),
        "prompt": "Berkas {sandbox}/app.py punya bug: project_dir() menerima nama folder berbahaya seperti \"../x\". "
                  "Perbaiki supaya hanya menerima huruf kecil, angka, dan tanda hubung, maksimal 40 karakter, "
                  "dan menolak nama kosong. Jangan ubah kode lain. Setelah itu jalankan {sandbox}/test.py sampai lulus.",
        "test": '''
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import app
assert app.project_dir("maya-ep-01").name == "maya-ep-01"
for bad in ("../x", "A B", "", "-x", "x" * 41):
    try:
        app.project_dir(bad)
    except ValueError:
        pass
    else:
        raise AssertionError(f"diterima: {bad!r}")
print("lulus")
''',
    },
    {
        "id": "09_cast",
        "kind": "test",
        "file": "app.py",
        "bug": ('    cast = [c for c in p.get("characters", []) if c.get("name", "").lower() in beat.lower()]\n    cast = cast or p.get("characters", [])\n',
                '    cast = p.get("characters", [])\n'),
        "prompt": "Berkas {sandbox}/app.py punya bug: build_prompt() selalu memasukkan semua tokoh, padahal hanya tokoh yang "
                  "disebut di beat yang boleh muncul. Perbaiki tanpa mengubah kode lain, lalu jalankan {sandbox}/test.py sampai lulus.",
        "test": '''
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import app
p = {"characters": [{"name": "Maya", "desc": "34, grey sweater"},
                    {"name": "Ray", "desc": "38, dark jacket"}],
     "location": "old house", "style": "Film grain."}
s = app.build_prompt(p, {"beat": "Ray opens the door.", "camera": "static"})
assert "Ray, 38" in s and "Maya" not in s, s
s2 = app.build_prompt(p, {"beat": "Maya waits alone.", "camera": ""})
assert "Maya, 34" in s2 and "Ray" not in s2, s2
print("lulus")
''',
    },
    {
        "id": "10_wrap",
        "kind": "test",
        "file": "episode.py",
        "bug": ('    if len(lines) > max_lines:\n        sys.exit(f"hook terlalu panjang: {len(lines)} baris, maksimal {max_lines}. Persingkat teksnya.")\n',
                '    lines = lines[:max_lines]\n'),
        "prompt": "Berkas {sandbox}/episode.py punya bug: wrap() memotong hook panjang diam-diam, padahal harus menolak "
                  "dengan SystemExit kalau lebih dari tiga baris. Perbaiki tanpa mengubah kode lain, lalu jalankan "
                  "{sandbox}/test.py sampai lulus.",
        "test": '''
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import episode
assert episode.wrap("Maya went home", width=18, max_lines=3) == "Maya went home"
try:
    episode.wrap("one two three four five six seven eight nine ten eleven twelve", width=6, max_lines=3)
except SystemExit:
    pass
else:
    raise AssertionError("hook panjang tidak ditolak")
print("lulus")
''',
    },
]
