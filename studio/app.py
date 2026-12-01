"""Studio drama: proyek cerita, prompt per shot, pelacak shot, dan perakit episode.

Bukan generator video. Mesin video tetap Google Flow (manual, kuota gratis).
Yang dipegang studio ini: ingatan proyek. Tokoh, lokasi, gaya, dan shot terakhir
tersimpan, jadi prompt shot berikutnya lahir dari konteks yang sama tanpa perlu
membaca ulang percakapan atau gambar lama.

usage: python3 -I studio/app.py [--port 8765] [--selftest]
Buka http://127.0.0.1:8765
"""
import argparse, json, re, subprocess, sys
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
STUDIO = ROOT / "jobs" / "studio"
PAGE = Path(__file__).resolve().parent / "index.html"
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]{0,40}$")


def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s[:40].strip("-")


def project_dir(slug):
    if not SLUG.match(slug or ""):
        raise ValueError("slug tidak sah")
    return STUDIO / slug


def load(slug):
    p = project_dir(slug) / "project.json"
    if not p.exists():
        raise FileNotFoundError(slug)
    return json.loads(p.read_text(encoding="utf-8"))


def save(slug, data):
    d = project_dir(slug)
    d.mkdir(parents=True, exist_ok=True)
    (d / "shots").mkdir(exist_ok=True)
    (d / "refs").mkdir(exist_ok=True)
    data["updated_at"] = now()
    (d / "project.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return data


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def build_prompt(p, shot):
    """Gabungkan konteks proyek dan isi shot jadi satu prompt siap tempel di Flow."""
    beat = shot.get("beat", "").strip().rstrip(".")
    cast = [c for c in p.get("characters", []) if c.get("name", "").lower() in beat.lower()]
    cast = cast or p.get("characters", [])
    people = "; ".join(f"{c['name']}, {c['desc']}" for c in cast if c.get("desc"))
    parts = ["Vertical 9:16", beat]
    if shot.get("camera"):
        parts.append(f"Camera: {shot['camera'].strip().rstrip('.')}")
    if p.get("location"):
        parts.append(p["location"].strip().rstrip("."))
    if people:
        parts.append(people)
    parts.append(p.get("style", "Documentary realism, film grain. No text, no subtitles, no logo.").strip())
    s = ". ".join(x for x in parts if x)
    return s if s.endswith(".") else s + "."


def start_frame(slug, sid):
    """Ambil frame terakhir shot jadi gambar start untuk shot berikutnya."""
    p = load(slug)
    shot = next((s for s in p["shots"] if s["id"] == sid), None)
    if not shot or shot.get("status") != "done":
        raise ValueError("shot belum selesai, frame belum ada")
    src = project_dir(slug) / shot["file"]
    if not src.exists():
        raise FileNotFoundError(str(src))
    out = project_dir(slug) / "refs" / f"start-{sid + 1:02d}.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.15", "-i", str(src),
                    "-frames:v", "1", "-q:v", "2", str(out)], check=True)
    shot["start_next"] = str(out.relative_to(project_dir(slug)))
    save(slug, p)
    return shot["start_next"]


def export_jobs(slug):
    """Tulis wan_jobs.json: prompt, gambar acuan, dan nama keluaran untuk notebook Colab."""
    d = project_dir(slug)
    p = load(slug)
    shots = []
    for s in p.get("shots", []):
        if s.get("status") == "done":
            continue
        start = d / "refs" / f"start-{s['id']:02d}.jpg"
        image = str(start.relative_to(d)) if start.exists() else p.get("image", "")
        shots.append({"id": s["id"], "prompt": s["prompt"], "image": image,
                      "out": f"shots/{s['id']:02d}.mp4"})
    if not shots:
        raise ValueError("tidak ada shot yang belum selesai")
    if any(not x["image"] for x in shots):
        raise ValueError("shot pertama butuh gambar acuan. Isi kolom Gambar acuan, "
                         "atau ambil frame akhir shot sebelumnya dulu")
    jobs = {"slug": slug, "size": "832*480", "fps": 24, "seconds": 5, "shots": shots}
    out = d / "wan_jobs.json"
    out.write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"path": str(out), "shots": len(shots)}


def assemble(slug, hook, shot_max):
    d = project_dir(slug)
    voice = d / "voice" / "maya.mp3"
    cmd = [sys.executable, "-I", str(ROOT / "scripts" / "episode.py"), str(d), "--hook", hook]
    if shot_max:
        cmd += ["--shot-max", str(shot_max)]
    if voice.exists():
        cmd += ["--voice", str(voice)]
    r = subprocess.run(cmd, text=True, capture_output=True)
    if r.returncode != 0:
        raise ValueError((r.stderr or r.stdout)[-500:])
    return (r.stdout or "").strip()


def handle(method, path, body):
    if path == "/api/projects" and method == "GET":
        STUDIO.mkdir(parents=True, exist_ok=True)
        out = []
        for f in sorted(STUDIO.glob("*/project.json")):
            p = json.loads(f.read_text(encoding="utf-8"))
            out.append({"slug": p["slug"], "title": p.get("title", ""),
                        "shots": len(p.get("shots", [])),
                        "done": sum(1 for s in p.get("shots", []) if s.get("status") == "done"),
                        "updated_at": p.get("updated_at", "")})
        return out

    if path == "/api/projects" and method == "POST":
        title = (body.get("title") or "").strip()
        slug = slugify(body.get("slug") or title)
        if not slug:
            raise ValueError("judul atau slug kosong")
        if (project_dir(slug) / "project.json").exists():
            raise ValueError("slug sudah dipakai")
        return save(slug, {"slug": slug, "title": title, "story": body.get("story", ""),
                           "characters": body.get("characters", []),
                           "location": body.get("location", ""),
                           "image": body.get("image", ""),
                           "style": "Documentary realism, muted colours, film grain. No text, no subtitles, no logo.",
                           "shots": [], "created_at": now()})

    m = re.match(r"^/api/projects/([^/]+)$", path)
    if m:
        slug = m.group(1)
        if method == "GET":
            return load(slug)
        if method == "PUT":
            p = load(slug)
            for k in ("title", "story", "characters", "location", "style", "image"):
                if k in body:
                    p[k] = body[k]
            return save(slug, p)

    m = re.match(r"^/api/projects/([^/]+)/shots$", path)
    if m and method == "POST":
        p = load(m.group(1))
        sid = len(p["shots"]) + 1
        shot = {"id": sid, "beat": body.get("beat", ""), "camera": body.get("camera", ""),
                "prompt": "", "status": "todo", "file": "", "made_at": ""}
        shot["prompt"] = build_prompt(p, shot)
        p["shots"].append(shot)
        return save(m.group(1), p)["shots"][-1]

    m = re.match(r"^/api/projects/([^/]+)/shots/(\d+)$", path)
    if m and method == "PUT":
        p = load(m.group(1))
        shot = next((s for s in p["shots"] if s["id"] == int(m.group(2))), None)
        if not shot:
            raise ValueError("shot tidak ada")
        for k in ("beat", "camera"):
            if k in body:
                shot[k] = body[k]
        shot["prompt"] = build_prompt(p, shot)
        return save(m.group(1), p)["shots"][int(m.group(2)) - 1]

    m = re.match(r"^/api/projects/([^/]+)/shots/(\d+)/done$", path)
    if m and method == "POST":
        slug, sid = m.group(1), int(m.group(2))
        p = load(slug)
        shot = next((s for s in p["shots"] if s["id"] == sid), None)
        if not shot:
            raise ValueError("shot tidak ada")
        rel = f"shots/{sid:02d}.mp4"
        if not (project_dir(slug) / rel).exists():
            raise ValueError(f"taruh videonya dulu di {rel}")
        shot.update({"status": "done", "file": rel, "made_at": now()})
        return save(slug, p)["shots"][sid - 1]

    m = re.match(r"^/api/projects/([^/]+)/shots/(\d+)/startframe$", path)
    if m and method == "POST":
        return {"path": start_frame(m.group(1), int(m.group(2)))}

    m = re.match(r"^/api/projects/([^/]+)/export$", path)
    if m and method == "POST":
        return export_jobs(m.group(1))

    m = re.match(r"^/api/projects/([^/]+)/assemble$", path)
    if m and method == "POST":
        return {"output": assemble(m.group(1), body.get("hook", ""), body.get("shot_max", 5))}

    raise ValueError("rute tidak dikenal")


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, payload, ctype="application/json"):
        raw = payload if isinstance(payload, bytes) else json.dumps(payload, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}") if n else {}

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            return self._send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        try:
            return self._send(200, handle("GET", path, {}))
        except FileNotFoundError:
            return self._send(404, {"error": "proyek tidak ada"})
        except Exception as e:
            return self._send(400, {"error": str(e)})

    def do_POST(self):
        try:
            return self._send(200, handle("POST", urlparse(self.path).path, self._body()))
        except Exception as e:
            return self._send(400, {"error": str(e)})

    def do_PUT(self):
        try:
            return self._send(200, handle("PUT", urlparse(self.path).path, self._body()))
        except Exception as e:
            return self._send(400, {"error": str(e)})

    def log_message(self, *a):
        pass


def selftest():
    p = {"characters": [{"name": "Maya", "desc": "34, grey knit sweater"}],
         "location": "old clapboard house, dusk", "style": "Film grain. No text."}
    s = build_prompt(p, {"beat": "Maya stops at the step.", "camera": "static"})
    assert "Maya, 34" in s and "Camera: static" in s and s.endswith("No text."), s
    assert build_prompt({"characters": [], "location": "", "style": ""},
                        {"beat": "Ray opens the door"}) == "Vertical 9:16. Ray opens the door."
    for bad in ("../x", "A B", "", "-x"):
        try:
            project_dir(bad)
            raise AssertionError(f"slug diterima: {bad!r}")
        except ValueError:
            pass
    assert slugify("Maya Ep 01!") == "maya-ep-01"
    print("selftest lulus")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
    else:
        print(f"studio drama di http://127.0.0.1:{a.port} (data: {STUDIO})")
        ThreadingHTTPServer(("127.0.0.1", a.port), Handler).serve_forever()
