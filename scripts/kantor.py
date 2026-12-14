"""Virtual office status from an event file, plus a localhost-only server.

usage: python kantor.py event <agent-id> start|stop     append one event (agent-id = file name in agents/)
       python kantor.py status                          print who is working now (JSON)
       python kantor.py serve [--port 8765]             serve kantor/dist and JSON endpoints on 127.0.0.1
       python kantor.py --selftest
Events: jobs/kantor-events.jsonl, one JSON line {t, agent, state}. Override with --file.
An agent counts as working only if its last event is `start` and younger than TTL.
"""
import argparse, json, sys, time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TTL = 600  # seconds; a `start` with no `stop` older than this is treated as idle (crashed agent)
STATES = ("start", "stop")


def agent_ids():
    return sorted(p.stem for p in (ROOT / "agents").glob("*.md"))


def compute(events, ids, now, ttl=TTL):
    last = {}
    for e in events:
        if isinstance(e, dict) and e.get("agent") in ids and e.get("state") in STATES:
            last[e["agent"]] = e

    def working(e):
        try:
            return e["state"] == "start" and 0 <= now - float(e["t"]) < ttl  # future t (clock jump) is not working
        except (KeyError, TypeError, ValueError):
            return False  # malformed event must not break the office
    return {i: i in last and working(last[i]) for i in ids}


def read_events(path):
    p = Path(path)
    if not p.exists():
        return []
    out = []
    for line in p.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            pass  # a half-written line must not break the office
    return out


# ponytail: re-reads the whole file on each request; cache by mtime or read the tail if it grows large
def status(path):
    return compute(read_events(path), agent_ids(), time.time())


def empty_studio():
    return {"generated_at": None, "project": None, "ideas": [], "scripts": [], "scores": [], "events": []}



def studio_payload(path):
    p = Path(path)
    if not p.exists():
        return empty_studio()
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        return empty_studio()
    return data if isinstance(data, dict) else empty_studio()


def make_handler(dist, path, studio_path, port):
    class H(SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=str(dist), **k)

        def do_GET(self):
            if self.headers.get("Host", "") not in (f"127.0.0.1:{port}", f"localhost:{port}"):
                self.send_error(403)  # blocks DNS rebinding: a web page cannot read JSON via another hostname
                return
            endpoint = self.path.split("?")[0]
            if endpoint == "/status.json":
                body = json.dumps(status(path)).encode()
            elif endpoint == "/studio.json":
                body = json.dumps(studio_payload(studio_path), ensure_ascii=False).encode()
            else:
                super().do_GET()
                return
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    return H


def serve(path, port):
    dist = ROOT / "kantor" / "dist"
    if not dist.is_dir():
        sys.exit("kantor/dist missing: run `npm run build` in kantor/ first")
    studio_path = ROOT / "jobs" / "studio" / "studio.json"
    handler = make_handler(dist, path, studio_path, port)
    srv = ThreadingHTTPServer(("127.0.0.1", port), handler)  # loopback only, never 0.0.0.0
    print(f"http://127.0.0.1:{port}")
    srv.serve_forever()


def selftest():
    ids = ["a", "b", "c"]
    ev = [{"t": 100, "agent": "a", "state": "start"}, {"t": 100, "agent": "b", "state": "start"},
          {"t": 150, "agent": "b", "state": "stop"}, {"t": 100, "agent": "zzz", "state": "start"},
          {"t": 100, "agent": "c", "state": "oops"}]
    assert compute(ev, ids, 200) == {"a": True, "b": False, "c": False}
    assert compute(ev, ids, 100 + TTL + 1)["a"] is False, "stale start must expire"
    bad = [None, [], {"agent": "a", "state": "start"}, {"agent": "b", "state": "start", "t": "x"}, {"agent": "c", "state": "start", "t": 999}]
    assert compute(bad, ids, 100) == {"a": False, "b": False, "c": False}, "malformed or future events are idle"
    assert compute([], ids, 0) == {"a": False, "b": False, "c": False}
    assert "ceo" in agent_ids()
    assert empty_studio()["generated_at"] is None
    print("kantor selftest ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", choices=["event", "status", "serve"])
    ap.add_argument("agent", nargs="?"); ap.add_argument("state", nargs="?", choices=STATES)
    ap.add_argument("--file", default=str(ROOT / "jobs" / "kantor-events.jsonl"))
    ap.add_argument("--port", type=int, default=8765); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.cmd == "event":
        if a.agent not in agent_ids() or not a.state:
            ap.error(f"event needs a known agent id and start|stop (known: {', '.join(agent_ids())})")
        Path(a.file).parent.mkdir(parents=True, exist_ok=True)
        with open(a.file, "a", encoding="utf-8") as f:
            f.write(json.dumps({"t": time.time(), "agent": a.agent, "state": a.state}) + "\n")
    elif a.cmd == "status":
        print(json.dumps(status(a.file), indent=1))
    elif a.cmd == "serve":
        serve(a.file, a.port)
    else:
        ap.error("command required")


if __name__ == "__main__":
    main()
