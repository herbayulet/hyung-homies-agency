import argparse
import json
import os
import sqlite3
import sys
import tempfile
from pathlib import Path

from . import db, export


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, f"{self.prog}: error: {message}\n")


def _positive_id(value):
    try:
        result = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer") from exc
    if result <= 0:
        raise argparse.ArgumentTypeError("must be positive")
    return result


def parser():
    ap = Parser(prog="python3 -m studio")
    ap.add_argument("--db", help="SQLite database path")
    commands = ap.add_subparsers(dest="command", required=True, parser_class=Parser)
    commands.add_parser("init")

    project = commands.add_parser("project")
    project_commands = project.add_subparsers(dest="action", required=True, parser_class=Parser)
    add = project_commands.add_parser("add")
    add.add_argument("--slug", required=True)
    add.add_argument("--title", required=True)
    add.add_argument("--language", default="en")
    project_commands.add_parser("list")

    idea = commands.add_parser("idea")
    idea_commands = idea.add_subparsers(dest="action", required=True, parser_class=Parser)
    add = idea_commands.add_parser("add")
    add.add_argument("--project", type=_positive_id, required=True)
    add.add_argument("--json", required=True)
    idea_commands.add_parser("list").add_argument("--status", choices=db.IDEA_STATUSES)
    idea_commands.add_parser("show").add_argument("id", type=_positive_id)
    for action in ("approve", "reject"):
        item = idea_commands.add_parser(action)
        item.add_argument("id", type=_positive_id)
        item.add_argument("--note", required=True)

    script = commands.add_parser("script")
    script_commands = script.add_subparsers(dest="action", required=True, parser_class=Parser)
    add = script_commands.add_parser("add")
    add.add_argument("--idea", type=_positive_id, required=True)
    add.add_argument("--json", required=True)
    script_commands.add_parser("list").add_argument("--status", choices=db.SCRIPT_STATUSES)
    script_commands.add_parser("show").add_argument("id", type=_positive_id)
    for action in ("approve", "reject"):
        item = script_commands.add_parser(action)
        item.add_argument("id", type=_positive_id)
        item.add_argument("--note", required=True)

    score = commands.add_parser("score")
    score_commands = score.add_subparsers(dest="action", required=True, parser_class=Parser)
    add = score_commands.add_parser("add")
    add.add_argument("--script", type=_positive_id, required=True)
    add.add_argument("--json", required=True)
    score_list = score_commands.add_parser("list")
    score_list.add_argument("--script", type=_positive_id)

    export_parser = commands.add_parser("export")
    export_parser.add_argument("--out", default=str(export.DEFAULT_EXPORT))
    commands.add_parser("selftest")
    return ap


def _smoke_test():
    idea = {
        "title": "Sample", "hook": "A hook", "premise": "A premise", "audience": "Adults",
        "value": "A lesson", "difficulty": "medium", "source_notes": "Original",
    }
    script = {
        "title": "Sample", "duration_sec": 4,
        "body": {"logline": "A man lies.", "scenes": [
            {"n": 1, "duration_sec": 4, "location": "Stop", "action": "He waits.",
             "dialogue": [], "camera": "Wide", "sfx": "Rain"}
        ], "ending": "He admits it."},
    }
    score = {"rubric": {key: 8 for key in db.RUBRIC},
             "notes": "Kekuatan: jelas. Kelemahan: lambat. Perbaikan: potong."}
    with tempfile.TemporaryDirectory() as temp:
        con = db.connect(Path(temp) / "studio.db")
        try:
            db.initialize(con)
            project = db.add_project(con, "selftest", "Selftest")
            idea_row = db.add_idea(con, project["id"], idea)
            script_row = db.add_script(con, idea_row["id"], script)
            score_row = db.add_score(con, script_row["id"], score)
            assert score_row["total"] == 80
            assert db.get_script(con, script_row["id"])["status"] == "scored"
            assert db.set_script_status(con, script_row["id"], "approved", "human approved")["status"] == "approved"
            assert db.get_idea(con, idea_row["id"])["status"] == "approved"
        finally:
            con.close()
    return {"ok": True}


def _dispatch(args, con):
    if args.command == "init":
        return {"ok": True, "initialized": True}
    if args.command == "project":
        if args.action == "add":
            return db.add_project(con, args.slug, args.title, args.language)
        return [dict(row) for row in con.execute("SELECT * FROM projects ORDER BY id")]
    if args.command == "idea":
        if args.action == "add":
            return db.add_idea(con, args.project, db.read_json(args.json))
        if args.action == "list":
            return db.list_ideas(con, args.status)
        if args.action == "show":
            return db.get_idea(con, args.id)
        status = "approved" if args.action == "approve" else "rejected"
        return db.set_idea_status(con, args.id, status, args.note)
    if args.command == "script":
        if args.action == "add":
            return db.add_script(con, args.idea, db.read_json(args.json))
        if args.action == "list":
            return db.list_scripts(con, args.status)
        if args.action == "show":
            return db.get_script(con, args.id)
        status = "approved" if args.action == "approve" else "rejected"
        return db.set_script_status(con, args.id, status, args.note)
    if args.command == "score":
        if args.action == "add":
            return db.add_score(con, args.script, db.read_json(args.json))
        return db.list_scores(con, args.script)
    if args.command == "export":
        return export.write_export(export.build_payload(con), args.out)
    raise db.StudioError("command required")


def main(argv=None):
    ap = parser()
    args = ap.parse_args(argv)
    if args.command == "selftest":
        result = _smoke_test()
    else:
        path = args.db or os.environ.get("STUDIO_DB") or db.DEFAULT_DB
        con = None
        try:
            con = db.connect(path)
            db.initialize(con)
            result = _dispatch(args, con)
        except (db.StudioError, OSError, ValueError, sqlite3.Error) as exc:
            print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
            return 1
        finally:
            if con is not None:
                con.close()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0
