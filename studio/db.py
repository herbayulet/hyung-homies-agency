import json
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB = ROOT / "jobs" / "studio" / "studio.db"
IDEA_STATUSES = ("draft", "approved", "rejected")
SCRIPT_STATUSES = ("draft", "scored", "approved", "rejected")
DIFFICULTIES = ("low", "medium", "high")
RUBRIC = (
    "hook", "entertainment", "originality", "clarity", "comedy",
    "emotion", "retention", "shareability", "feasibility", "originality_risk",
)


class StudioError(Exception):
    pass


def timestamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def connect(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys=ON")
    return con


def initialize(con):
    con.executescript("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY,
            slug TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            language TEXT NOT NULL,
            status TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS ideas (
            id INTEGER PRIMARY KEY,
            project_id INTEGER NOT NULL REFERENCES projects(id),
            title TEXT NOT NULL,
            hook TEXT NOT NULL,
            premise TEXT NOT NULL,
            audience TEXT NOT NULL,
            value TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            source_notes TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('draft', 'approved', 'rejected')),
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS scripts (
            id INTEGER PRIMARY KEY,
            idea_id INTEGER NOT NULL REFERENCES ideas(id),
            title TEXT NOT NULL,
            version INTEGER NOT NULL,
            body_json TEXT NOT NULL,
            duration_sec INTEGER NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('draft', 'scored', 'approved', 'rejected')),
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            UNIQUE(idea_id, version)
        );
        CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY,
            script_id INTEGER NOT NULL REFERENCES scripts(id),
            rubric_json TEXT NOT NULL,
            total INTEGER NOT NULL CHECK(total BETWEEN 10 AND 100),
            notes TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY,
            entity_type TEXT NOT NULL,
            entity_id INTEGER NOT NULL,
            action TEXT NOT NULL,
            actor TEXT NOT NULL,
            note TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
    """)


def _object(data, required, allowed=None):
    if not isinstance(data, dict):
        raise StudioError("JSON root must be an object")
    allowed = set(required if allowed is None else allowed)
    unknown = sorted(set(data) - allowed)
    missing = sorted(set(required) - set(data))
    if unknown:
        raise StudioError(f"unknown fields: {', '.join(unknown)}")
    if missing:
        raise StudioError(f"missing fields: {', '.join(missing)}")
    return data


def _text(value, name):
    if not isinstance(value, str) or not value.strip():
        raise StudioError(f"{name} must be a non-empty string")
    return value.strip()


def _positive_int(value, name):
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise StudioError(f"{name} must be a positive integer")
    return value


def validate_idea(data):
    fields = ("title", "hook", "premise", "audience", "value", "difficulty", "source_notes")
    _object(data, fields)
    values = {key: _text(data[key], key) for key in fields}
    if values["difficulty"] not in DIFFICULTIES:
        raise StudioError(f"difficulty must be one of: {', '.join(DIFFICULTIES)}")
    return values


def validate_script(data):
    _object(data, ("title", "duration_sec", "body"))
    title = _text(data["title"], "title")
    duration = _positive_int(data["duration_sec"], "duration_sec")
    body = _object(data["body"], ("logline", "scenes", "ending"))
    logline = _text(body["logline"], "body.logline")
    ending = _text(body["ending"], "body.ending")
    if not isinstance(body["scenes"], list) or not body["scenes"]:
        raise StudioError("body.scenes must be a non-empty array")
    scenes = []
    for index, scene in enumerate(body["scenes"], 1):
        prefix = f"body.scenes[{index}]"
        _object(scene, ("n", "duration_sec", "location", "action", "dialogue", "camera", "sfx"))
        item = {
            "n": _positive_int(scene["n"], f"{prefix}.n"),
            "duration_sec": _positive_int(scene["duration_sec"], f"{prefix}.duration_sec"),
            "location": _text(scene["location"], f"{prefix}.location"),
            "action": _text(scene["action"], f"{prefix}.action"),
            "camera": _text(scene["camera"], f"{prefix}.camera"),
            "sfx": _text(scene["sfx"], f"{prefix}.sfx"),
        }
        if not isinstance(scene["dialogue"], list):
            raise StudioError(f"{prefix}.dialogue must be an array")
        dialogue = []
        for line_no, line in enumerate(scene["dialogue"], 1):
            line_prefix = f"{prefix}.dialogue[{line_no}]"
            _object(line, ("character", "line"))
            dialogue.append({
                "character": _text(line["character"], f"{line_prefix}.character"),
                "line": _text(line["line"], f"{line_prefix}.line"),
            })
        item["dialogue"] = dialogue
        scenes.append(item)
    return title, duration, {"logline": logline, "scenes": scenes, "ending": ending}


def validate_score(data):
    _object(data, ("rubric", "notes"))
    rubric = _object(data["rubric"], RUBRIC)
    for key, value in rubric.items():
        if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 10:
            raise StudioError(f"rubric.{key} must be an integer from 1 to 10")
    notes = _text(data["notes"], "notes").casefold()
    markers = (
        ("kekuatan", "strength"),
        ("kelemahan", "weakness"),
        ("saran", "perbaikan", "suggestion", "improvement"),
    )
    if not all(any(word in notes for word in group) for group in markers):
        raise StudioError("notes must include strengths, weaknesses, and an improvement suggestion")
    return dict(rubric), _text(data["notes"], "notes"), sum(rubric.values())


def read_json(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise StudioError(f"cannot read JSON file: {exc}") from exc
    if not isinstance(data, dict):
        raise StudioError("JSON root must be an object")
    return data


def _row(con, table, entity_id):
    row = con.execute(f"SELECT * FROM {table} WHERE id=?", (entity_id,)).fetchone()
    if row is None:
        raise StudioError(f"{table[:-1]} {entity_id} not found")
    return dict(row)


def _event(con, entity_type, entity_id, action, note="", at=None):
    con.execute(
        "INSERT INTO events(entity_type, entity_id, action, actor, note, created_at) VALUES(?, ?, ?, 'cli', ?, ?)",
        (entity_type, entity_id, action, note, at or timestamp()),
    )


def add_project(con, slug, title, language="en"):
    if not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise StudioError("slug must contain lowercase letters, digits, and single hyphens")
    title, language = _text(title, "title"), _text(language, "language")
    at = timestamp()
    try:
        with con:
            cur = con.execute(
                "INSERT INTO projects(slug, title, language, status, created_at) VALUES(?, ?, ?, 'active', ?)",
                (slug, title, language, at),
            )
            project_id = cur.lastrowid
            _event(con, "project", project_id, "add", title, at)
    except sqlite3.IntegrityError as exc:
        raise StudioError(f"project slug already exists: {slug}") from exc
    return _row(con, "projects", project_id)


def add_idea(con, project_id, data):
    values = validate_idea(data)
    if con.execute("SELECT 1 FROM projects WHERE id=?", (project_id,)).fetchone() is None:
        raise StudioError(f"project {project_id} not found")
    at = timestamp()
    with con:
        cur = con.execute(
            """INSERT INTO ideas(project_id, title, hook, premise, audience, value, difficulty,
                                 source_notes, status, created_at, updated_at)
               VALUES(?, ?, ?, ?, ?, ?, ?, ?, 'draft', ?, ?)""",
            (project_id, *(values[k] for k in ("title", "hook", "premise", "audience", "value",
                                               "difficulty", "source_notes")), at, at),
        )
        idea_id = cur.lastrowid
        _event(con, "idea", idea_id, "add", values["title"], at)
    return _row(con, "ideas", idea_id)


def list_ideas(con, status=None):
    if status is not None and status not in IDEA_STATUSES:
        raise StudioError(f"invalid idea status: {status}")
    query, params = "SELECT * FROM ideas", ()
    if status is not None:
        query += " WHERE status=?"
        params = (status,)
    return [dict(row) for row in con.execute(query + " ORDER BY updated_at DESC, id DESC", params)]


def get_idea(con, idea_id):
    return _row(con, "ideas", idea_id)


def set_idea_status(con, idea_id, status, note):
    note = _text(note, "note")
    idea = get_idea(con, idea_id)
    if idea["status"] != "draft":
        raise StudioError(f"idea {idea_id} is already {idea['status']}")
    at = timestamp()
    with con:
        con.execute("UPDATE ideas SET status=?, updated_at=? WHERE id=?", (status, at, idea_id))
        _event(con, "idea", idea_id, status, note, at)
    return get_idea(con, idea_id)


def add_script(con, idea_id, data):
    title, duration, body = validate_script(data)
    if con.execute("SELECT 1 FROM ideas WHERE id=?", (idea_id,)).fetchone() is None:
        raise StudioError(f"idea {idea_id} not found")
    at = timestamp()
    with con:
        version = con.execute(
            "SELECT COALESCE(MAX(version), 0)+1 FROM scripts WHERE idea_id=?", (idea_id,)
        ).fetchone()[0]
        cur = con.execute(
            """INSERT INTO scripts(idea_id, title, version, body_json, duration_sec, status, created_at, updated_at)
               VALUES(?, ?, ?, ?, ?, 'draft', ?, ?)""",
            (idea_id, title, version, json.dumps(body, ensure_ascii=False), duration, at, at),
        )
        script_id = cur.lastrowid
        _event(con, "script", script_id, "add", title, at)
    return get_script(con, script_id)


def _script_dict(row):
    item = dict(row)
    item["body"] = json.loads(item.pop("body_json"))
    return item


def get_script(con, script_id):
    row = con.execute("SELECT * FROM scripts WHERE id=?", (script_id,)).fetchone()
    if row is None:
        raise StudioError(f"script {script_id} not found")
    return _script_dict(row)


def list_scripts(con, status=None):
    if status is not None and status not in SCRIPT_STATUSES:
        raise StudioError(f"invalid script status: {status}")
    query, params = "SELECT * FROM scripts", ()
    if status is not None:
        query += " WHERE status=?"
        params = (status,)
    return [_script_dict(row) for row in con.execute(query + " ORDER BY updated_at DESC, id DESC", params)]


def set_script_status(con, script_id, status, note):
    note = _text(note, "note")
    script = get_script(con, script_id)
    if status == "approved":
        if script["status"] != "scored":
            raise StudioError("script approve requires a scored script")
        if con.execute("SELECT 1 FROM scores WHERE script_id=? LIMIT 1", (script_id,)).fetchone() is None:
            raise StudioError("script approve requires at least one score")
        if get_idea(con, script["idea_id"])["status"] == "rejected":
            raise StudioError("cannot approve a script whose idea is rejected")
    elif script["status"] not in ("draft", "scored"):
        raise StudioError(f"script {script_id} is already {script['status']}")
    at = timestamp()
    with con:
        con.execute("UPDATE scripts SET status=?, updated_at=? WHERE id=?", (status, at, script_id))
        _event(con, "script", script_id, status, note, at)
        if status == "approved":
            idea_id = script["idea_id"]
            con.execute("UPDATE ideas SET status='approved', updated_at=? WHERE id=?", (at, idea_id))
    return get_script(con, script_id)


def add_score(con, script_id, data):
    rubric, notes, total = validate_score(data)
    script = get_script(con, script_id)
    at = timestamp()
    with con:
        cur = con.execute(
            "INSERT INTO scores(script_id, rubric_json, total, notes, created_at) VALUES(?, ?, ?, ?, ?)",
            (script_id, json.dumps(rubric, sort_keys=True), total, notes, at),
        )
        score_id = cur.lastrowid
        _event(con, "score", score_id, "add", notes, at)
        if script["status"] == "draft":
            con.execute("UPDATE scripts SET status='scored', updated_at=? WHERE id=?", (at, script_id))
    return get_score(con, score_id)


def _score_dict(row):
    item = dict(row)
    item["rubric"] = json.loads(item.pop("rubric_json"))
    return item


def get_score(con, score_id):
    row = con.execute("SELECT * FROM scores WHERE id=?", (score_id,)).fetchone()
    if row is None:
        raise StudioError(f"score {score_id} not found")
    return _score_dict(row)


def list_scores(con, script_id=None):
    query, params = "SELECT * FROM scores", ()
    if script_id is not None:
        query += " WHERE script_id=?"
        params = (script_id,)
    return [_score_dict(row) for row in con.execute(query + " ORDER BY created_at DESC, id DESC", params)]
