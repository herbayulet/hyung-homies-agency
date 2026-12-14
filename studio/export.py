import json
from pathlib import Path

from .db import ROOT, timestamp

DEFAULT_EXPORT = ROOT / "jobs" / "studio" / "studio.json"


def empty_payload(generated_at=None):
    return {
        "generated_at": generated_at,
        "project": None,
        "ideas": [],
        "scripts": [],
        "scores": [],
        "events": [],
    }


def build_payload(con):
    # The office contract has one project; keep its first-created project as the stable primary.
    project = con.execute("SELECT id, slug, title FROM projects ORDER BY id LIMIT 1").fetchone()
    if project is None:
        return empty_payload(timestamp())
    project = dict(project)
    project_id = project.pop("id")
    ideas = [dict(row) for row in con.execute(
        "SELECT * FROM ideas WHERE project_id=? ORDER BY updated_at DESC, id DESC", (project_id,)
    )]
    idea_ids = [item["id"] for item in ideas]
    scripts = []
    if idea_ids:
        marks = ",".join("?" for _ in idea_ids)
        for row in con.execute(
            f"SELECT * FROM scripts WHERE idea_id IN ({marks}) ORDER BY updated_at DESC, id DESC", idea_ids
        ):
            item = dict(row)
            item["body"] = json.loads(item.pop("body_json"))
            scripts.append(item)
    script_ids = [item["id"] for item in scripts]
    scores = []
    if script_ids:
        marks = ",".join("?" for _ in script_ids)
        for row in con.execute(
            f"SELECT * FROM scores WHERE script_id IN ({marks}) ORDER BY created_at DESC, id DESC", script_ids
        ):
            item = dict(row)
            item["rubric"] = json.loads(item.pop("rubric_json"))
            scores.append(item)
    entities = [("project", project_id)]
    entities += [("idea", item["id"]) for item in ideas]
    entities += [("script", item["id"]) for item in scripts]
    entities += [("score", item["id"]) for item in scores]
    where = " OR ".join("(entity_type=? AND entity_id=?)" for _ in entities)
    params = [value for pair in entities for value in pair]
    events = [dict(row) for row in con.execute(
        f"SELECT * FROM events WHERE {where} ORDER BY created_at DESC, id DESC", params
    )]
    return {
        "generated_at": timestamp(),
        "project": project,
        "ideas": ideas,
        "scripts": scripts,
        "scores": scores,
        "events": events,
    }


def write_export(payload, path=DEFAULT_EXPORT):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return payload
