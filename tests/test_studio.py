import http.client
import json
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path

from studio import db, export
from scripts.kantor import empty_studio, make_handler, studio_payload


IDEA = {
    "title": "The Last Honest Queue",
    "hook": "Everyone in this queue is lying about one thing.",
    "premise": "A man joins a queue that turns out to be a trial for liars.",
    "audience": "English-speaking short-form viewers, 18-34",
    "value": "Small lies compound faster than people admit.",
    "difficulty": "medium",
    "source_notes": "Original premise. No reference creator.",
}
SCRIPT = {
    "title": "The Last Honest Queue",
    "duration_sec": 4,
    "body": {
        "logline": "A man lies to skip a queue and ends up judging himself.",
        "scenes": [{
            "n": 1,
            "duration_sec": 4,
            "location": "Night bus stop",
            "action": "Two men stand in a queue that goes nowhere.",
            "dialogue": [{"character": "Budi", "line": "This is the line for the 9:15."}],
            "camera": "Wide, static",
            "sfx": "Rain on metal",
        }],
        "ending": "He admits the lie and the queue moves.",
    },
}
SCORE = {
    "rubric": {key: value for key, value in zip(db.RUBRIC, (8, 8, 9, 8, 8, 7, 8, 8, 9, 8))},
    "notes": "Kekuatan: twist jelas. Kelemahan: scene 2 lambat. Perbaikan: potong 3 detik.",
}


class StudioTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.con = db.connect(Path(self.temp.name) / "studio.db")
        db.initialize(self.con)

    def tearDown(self):
        self.con.close()
        self.temp.cleanup()

    def make_script(self):
        project = db.add_project(self.con, "hyung-homies", "Hyung Homies")
        idea = db.add_idea(self.con, project["id"], IDEA)
        return idea, db.add_script(self.con, idea["id"], SCRIPT)

    def test_schema_foreign_keys_and_add_list_show(self):
        self.assertEqual(self.con.execute("PRAGMA foreign_keys").fetchone()[0], 1)
        with self.assertRaises(db.sqlite3.IntegrityError):
            self.con.execute(
                "INSERT INTO ideas(project_id,title,hook,premise,audience,value,difficulty,source_notes,status,created_at,updated_at) "
                "VALUES(999,'x','x','x','x','x','x','x','draft','t','t')"
            )
        project = db.add_project(self.con, "hyung-homies", "Hyung Homies")
        idea = db.add_idea(self.con, project["id"], IDEA)
        self.assertEqual(db.list_ideas(self.con, "draft")[0]["id"], idea["id"])
        self.assertEqual(db.get_idea(self.con, idea["id"])["status"], "draft")
        with self.assertRaises(db.StudioError):
            db.add_project(self.con, "hyung-homies", "Duplicate")

    def test_json_validation_rejects_unknown_and_invalid_fields(self):
        with self.assertRaisesRegex(db.StudioError, "unknown fields"):
            db.validate_idea({**IDEA, "extra": 1})
        with self.assertRaisesRegex(db.StudioError, "difficulty"):
            db.validate_idea({**IDEA, "difficulty": "extreme"})
        bad_script = json.loads(json.dumps(SCRIPT))
        bad_script["body"]["scenes"][0]["extra"] = "no"
        with self.assertRaisesRegex(db.StudioError, "unknown fields"):
            db.validate_script(bad_script)
        bad_score = json.loads(json.dumps(SCORE))
        bad_score["rubric"]["hook"] = True
        with self.assertRaisesRegex(db.StudioError, "integer"):
            db.validate_score(bad_score)
        with self.assertRaisesRegex(db.StudioError, "improvement suggestion"):
            db.validate_score({"rubric": SCORE["rubric"], "notes": "No required sections"})

    def test_score_approve_parent_idea_and_event_log(self):
        idea, script = self.make_script()
        with self.assertRaisesRegex(db.StudioError, "requires a scored script"):
            db.set_script_status(self.con, script["id"], "approved", "approve")
        score = db.add_score(self.con, script["id"], SCORE)
        self.assertEqual(score["total"], 81)
        self.assertEqual(db.get_script(self.con, script["id"])["status"], "scored")
        db.set_script_status(self.con, script["id"], "approved", "human approved")
        self.assertEqual(db.get_idea(self.con, idea["id"])["status"], "approved")
        self.assertEqual(db.get_script(self.con, script["id"])["status"], "approved")
        self.assertEqual(
            self.con.execute("SELECT COUNT(*) FROM events").fetchone()[0],
            5,
        )
        db.add_score(self.con, script["id"], SCORE)
        self.assertEqual(db.get_script(self.con, script["id"])["status"], "approved")

    def test_reject_requires_note_and_terminal_states(self):
        project = db.add_project(self.con, "reject-case", "Reject Case")
        idea = db.add_idea(self.con, project["id"], IDEA)
        with self.assertRaisesRegex(db.StudioError, "note"):
            db.set_idea_status(self.con, idea["id"], "rejected", " ")
        db.set_idea_status(self.con, idea["id"], "rejected", "not a fit")
        with self.assertRaisesRegex(db.StudioError, "already rejected"):
            db.set_idea_status(self.con, idea["id"], "approved", "change")
        script = db.add_script(self.con, idea["id"], SCRIPT)
        db.set_script_status(self.con, script["id"], "rejected", "not ready")
        db.add_score(self.con, script["id"], SCORE)
        self.assertEqual(db.get_script(self.con, script["id"])["status"], "rejected")

    def test_script_approval_does_not_override_rejected_idea(self):
        project = db.add_project(self.con, "rejected-idea", "Rejected Idea")
        idea = db.add_idea(self.con, project["id"], IDEA)
        db.set_idea_status(self.con, idea["id"], "rejected", "not a fit")
        script = db.add_script(self.con, idea["id"], SCRIPT)
        db.add_score(self.con, script["id"], SCORE)
        with self.assertRaisesRegex(db.StudioError, "idea is rejected"):
            db.set_script_status(self.con, script["id"], "approved", "approve")
        self.assertEqual(db.get_idea(self.con, idea["id"])["status"], "rejected")
        self.assertEqual(db.get_script(self.con, script["id"])["status"], "scored")

    def test_export_contains_parsed_json_and_project_records(self):
        _, script = self.make_script()
        db.add_score(self.con, script["id"], SCORE)
        payload = export.build_payload(self.con)
        self.assertEqual(payload["project"], {"slug": "hyung-homies", "title": "Hyung Homies"})
        self.assertEqual(payload["scripts"][0]["body"], SCRIPT["body"])
        self.assertEqual(payload["scores"][0]["rubric"], SCORE["rubric"])
        self.assertTrue(payload["generated_at"].endswith("Z"))
        empty = export.empty_payload()
        self.assertIsNone(empty["generated_at"])
        self.assertEqual(empty["ideas"], [])

    def test_studio_endpoint_serves_file_and_empty_fallback(self):
        root = Path(self.temp.name)
        missing = studio_payload(root / "missing.json")
        self.assertIsNone(missing["generated_at"])
        self.assertEqual(missing["events"], [])
        bad = root / "bad.json"
        bad.write_text("{", encoding="utf-8")
        self.assertEqual(studio_payload(bad), empty_studio())
        data = {"generated_at": "2026-12-11T12:00:00Z", "ideas": []}
        studio_file = root / "studio.json"
        studio_file.write_text(json.dumps(data), encoding="utf-8")
        self.assertEqual(studio_payload(studio_file), data)

        dist = root / "dist"
        dist.mkdir()
        server = ThreadingHTTPServer(
            ("127.0.0.1", 0), make_handler(dist, root / "events.jsonl", studio_file, 8765)
        )
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            conn = http.client.HTTPConnection("127.0.0.1", server.server_port)
            conn.request("GET", "/studio.json", headers={"Host": "127.0.0.1:8765"})
            response = conn.getresponse()
            self.assertEqual(response.status, 200)
            self.assertEqual(response.getheader("Cache-Control"), "no-store")
            self.assertEqual(json.loads(response.read()), data)
            conn.close()
        finally:
            server.shutdown()
            server.server_close()
            thread.join()


if __name__ == "__main__":
    unittest.main()
