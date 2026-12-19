"""Acceptance tests. Run with:  python3 -m unittest discover -s tests -v

Each test starts the real server in a subprocess against a temporary data directory.
"""
import base64
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os
import re
import secrets
import socket
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import content  # noqa: E402


TEST_DB_BASE = os.environ.get("TEST_DATABASE_URL", "").strip()


def create_test_database():
    """Each test server gets its own fresh PostgreSQL database (only when TEST_DATABASE_URL is set)."""
    import psycopg
    from urllib.parse import urlparse, urlunparse
    name = "vc_test_" + secrets.token_hex(5)
    with psycopg.connect(TEST_DB_BASE, autocommit=True) as admin:
        admin.execute(f"CREATE DATABASE {name}")
    parts = urlparse(TEST_DB_BASE)
    return urlunparse(parts._replace(path="/" + name)), name


def drop_test_database(name):
    import psycopg
    with psycopg.connect(TEST_DB_BASE, autocommit=True) as admin:
        admin.execute(f"DROP DATABASE IF EXISTS {name} WITH (FORCE)")


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class Server:
    def __init__(self, data_dir, env_extra=None, wait=True, db=None):
        self.data_dir = Path(data_dir)
        self.port = free_port()
        env = {k: v for k, v in os.environ.items()
               if k not in ("PRODUCTION", "ADMIN_PASSWORD", "CREATE_DEMO_STUDENT", "COOKIE_SECURE", "DATABASE_URL")}
        env.update({"DATA_DIR": str(self.data_dir), "PORT": str(self.port), "HOST": "127.0.0.1"})
        self.db_url, self.db_name = db if db else (None, None)
        if not db:
            if not TEST_DB_BASE:
                raise unittest.SkipTest("set TEST_DATABASE_URL to a PostgreSQL server to run the tests")
            self.db_url, self.db_name = create_test_database()
        env["DATABASE_URL"] = self.db_url
        env.update(env_extra or {})
        self.log = open(self.data_dir / f"server-{self.port}.log", "w")
        self.proc = subprocess.Popen([sys.executable, str(ROOT / "server.py")], env=env,
                                     stdout=self.log, stderr=subprocess.STDOUT)
        self.base = f"http://127.0.0.1:{self.port}"
        if wait:
            self.wait_ready()

    def wait_ready(self):
        for _ in range(150):
            if self.proc.poll() is not None:
                raise RuntimeError("server exited early: " + self.output())
            try:
                with urllib.request.urlopen(self.base + "/healthz", timeout=1):
                    return
            except Exception:
                time.sleep(0.1)
        raise RuntimeError("server did not start: " + self.output())

    def output(self):
        self.log.flush()
        return Path(self.log.name).read_text()

    def stop(self, keep_db=False):
        if self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(10)
            except subprocess.TimeoutExpired:
                self.proc.kill()
        self.log.close()
        if self.db_name and not keep_db:
            drop_test_database(self.db_name)


def db_run(srv, sql, params=()):
    """Run one statement against the server's PostgreSQL database."""
    import psycopg
    with psycopg.connect(srv.db_url, autocommit=True, prepare_threshold=None) as conn:
        cursor = conn.execute(sql.replace("?", "%s"), params)
        return cursor.fetchall() if cursor.description else []


def db_approve(srv, uid):
    db_run(srv, "UPDATE users SET approval_status = 'approved' WHERE id = ?", (uid,))


def correct_answers(srv, session_id):
    """Read the server-side answer key for one quiz session (the browser never receives it)."""
    row = db_run(srv, "SELECT questions_json FROM quiz_sessions WHERE id = ?", (session_id,))[0]
    return [q["correct_index"] for q in json.loads(row[0])]


def take_quiz(client, srv, quiz_id, wrong=False):
    status, started = client.req("POST", f"/api/quizzes/{quiz_id}/start")
    assert status == 201, started
    answers = correct_answers(srv, started["session_id"])
    if wrong:
        answers = [(a + 1) % 4 for a in answers]
    return client.req("POST", "/api/quizzes/submit", {"session_id": started["session_id"], "answers": answers})


class Client:
    def __init__(self, server, auto_approve=True):
        self.server = server
        self.cookie = None
        self.auto_approve = auto_approve

    def req(self, method, path, body=None, raw=False):
        headers = {}
        data = None
        if path == "/api/register" and isinstance(body, dict):
            body = dict(body)
            body.setdefault("email", f"{body.get('username', 'learner')}@example.com")
            body.setdefault("phone", "03001234567")
            body.setdefault("cnic", f"35202-{secrets.randbelow(10**7):07d}-{secrets.randbelow(10)}")
        if body is not None:
            data = json.dumps(body).encode()
            headers["Content-Type"] = "application/json"
        if self.cookie:
            headers["Cookie"] = f"pcsp_sid={self.cookie}"
        request = urllib.request.Request(self.server.base + path, data=data, method=method, headers=headers)
        try:
            response = urllib.request.urlopen(request, timeout=30)
        except urllib.error.HTTPError as err:
            response = err
        for value in response.headers.get_all("Set-Cookie") or []:
            match = re.match(r"pcsp_sid=([^;]*)", value)
            if match:
                self.cookie = match.group(1) or None
        payload = response.read()
        status = response.getcode()
        if path == "/api/register" and status == 201 and self.auto_approve:
            db_approve(self.server, json.loads(payload)["user"]["id"])
        if raw:
            return status, payload
        return status, (json.loads(payload) if payload else {})

    def login(self, username, password):
        status, _ = self.req("POST", "/api/login", {"username": username, "password": password})
        return status


class PortalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.srv = Server(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.srv.stop()
        cls.tmp.cleanup()

    def new_student(self):
        client = Client(self.srv)
        username = "st" + secrets.token_hex(4)
        status, data = client.req("POST", "/api/register",
                                  {"name": "Test Student", "username": username, "password": "Passw0rd!"})
        self.assertEqual(status, 201, data)
        return client, data["user"]

    def admin(self):
        client = Client(self.srv)
        self.assertEqual(client.login("admin", "Admin@123"), 200)
        return client

    def student_id(self, admin, username):
        _, data = admin.req("GET", "/api/admin/users")
        return next(u for u in data["users"] if u["username"] == username)

    def mark_all_progress(self, client):
        for n in range(1, 27):
            client.req("PUT", "/api/progress", {"item_key": f"w{n}", "completed": True})
        for n in range(1, 7):
            client.req("PUT", "/api/progress", {"item_key": f"m{n}", "completed": True})

    # 1. Fresh start seeds the database; login works; wrong password rejected
    def test_01_seed_login_and_wrong_password(self):
        admin = Client(self.srv)
        self.assertEqual(admin.login("admin", "Admin@123"), 200)
        self.assertEqual(admin.req("GET", "/api/me")[1]["user"]["role"], "admin")
        student = Client(self.srv)
        self.assertEqual(student.login("student", "Student@123"), 200)
        self.assertEqual(Client(self.srv).login("admin", "wrong-password"), 401)
        _, content_data = student.req("GET", "/api/content")
        self.assertEqual(len(content_data["lessons"]), 26)
        self.assertEqual(len(content_data["modules"]), 6)
        _, quizzes = student.req("GET", "/api/quizzes")
        self.assertEqual(len(quizzes["quizzes"]), 6)
        self.assertTrue(all("questions" not in q for q in quizzes["quizzes"]))
        self.assertTrue(all(q["question_count"] >= 5 for q in quizzes["quizzes"]))

    # 2. Students get 403 on admin routes; anonymous gets 401
    def test_02_role_checks(self):
        anon = Client(self.srv)
        self.assertEqual(anon.req("GET", "/api/admin/users")[0], 401)
        student = Client(self.srv)
        student.login("student", "Student@123")
        self.assertEqual(student.req("GET", "/api/admin/users")[0], 403)
        self.assertEqual(student.req("POST", "/api/announcements", {"title": "Hi", "body": "x"})[0], 403)
        self.assertEqual(student.req("GET", "/api/admin/assignments")[0], 403)

    # 3. Progress persists after re-login
    def test_03_progress_persists(self):
        client, user = self.new_student()
        self.assertEqual(client.req("PUT", "/api/progress", {"item_key": "w1", "completed": True})[0], 200)
        status, data = client.req("PUT", "/api/progress", {"item_key": "m1", "completed": True})
        self.assertEqual(status, 200)
        self.assertEqual(data["lessons_done"], 1)
        self.assertEqual(data["modules_done"], 1)
        fresh = Client(self.srv)
        self.assertEqual(fresh.login(user["username"], "Passw0rd!"), 200)
        _, progress = fresh.req("GET", "/api/progress")
        self.assertTrue(progress["items"]["w1"])
        self.assertTrue(progress["items"]["m1"])
        self.assertEqual(progress["percent"], round(2 / 32 * 100))

    # 4. Quiz: best score kept, attempts counted, admin sees the quiz average
    def test_04_quiz_best_score_kept(self):
        client, user = self.new_student()
        status, quizzes = client.req("GET", "/api/quizzes")
        quiz_id = quizzes["quizzes"][0]["id"]
        status, first = take_quiz(client, self.srv, quiz_id)
        self.assertEqual(status, 200)
        self.assertEqual(first["score"], 5)
        self.assertTrue(first["passed"])
        self.assertEqual(len(first["review"]), 5)
        self.assertIn("explanation", first["review"][0])
        status, second = take_quiz(client, self.srv, quiz_id, wrong=True)
        self.assertEqual(status, 200)
        self.assertEqual(second["score"], 0)
        self.assertEqual(second["best_score"], 5)
        self.assertEqual(second["attempts"], 2)
        _, after = client.req("GET", "/api/quizzes")
        self.assertEqual(after["quizzes"][0]["result"]["best_score"], 5)
        self.assertEqual(after["quizzes"][0]["result"]["attempts"], 2)
        admin = self.admin()
        row = self.student_id(admin, user["username"])
        self.assertEqual(row["quizzes_attempted"], 1)
        # Best score 5/5 on one quiz, the other five count as 0%: average over six quizzes
        self.assertEqual(row["quiz_average"], round(100 / 6))

    # 5. Assignment: upload, reject exe, grade, feedback, download rules
    def test_05_assignment_flow(self):
        owner, owner_user = self.new_student()
        other, _ = self.new_student()
        payload = b"Scan result: no open ports except 22.\n"
        status, data = owner.req("POST", "/api/assignments", {
            "week": 3, "title": "Nmap evidence", "body": "See attached.",
            "filename": "scan.txt", "file_base64": base64.b64encode(payload).decode()})
        self.assertEqual(status, 201, data)
        aid = data["assignment"]["id"]
        self.assertEqual(data["assignment"]["status"], "submitted")
        self.assertNotIn("stored_path", data["assignment"])

        status, data = owner.req("POST", "/api/assignments", {
            "week": 3, "title": "Bad upload", "filename": "tool.exe",
            "file_base64": base64.b64encode(b"MZ").decode()})
        self.assertEqual(status, 400)
        self.assertIn("not allowed", data["error"])

        self.assertEqual(owner.req("GET", f"/api/assignments/{aid}/file", raw=True)[1], payload)
        self.assertEqual(other.req("GET", f"/api/assignments/{aid}/file")[0], 403)

        admin = self.admin()
        status, queue = admin.req("GET", "/api/admin/assignments")
        self.assertEqual(status, 200)
        self.assertEqual(queue["assignments"][0]["status"], "submitted")
        status, _ = admin.req("POST", f"/api/admin/assignments/{aid}/grade",
                              {"status": "passed", "grade": 82, "feedback": "Clear and reproducible."})
        self.assertEqual(status, 200)
        self.assertEqual(admin.req("GET", f"/api/assignments/{aid}/file", raw=True)[0], 200)

        _, mine = owner.req("GET", "/api/assignments")
        graded = next(a for a in mine["assignments"] if a["id"] == aid)
        self.assertEqual(graded["status"], "passed")
        self.assertEqual(graded["grade"], 82)
        self.assertEqual(graded["feedback"], "Clear and reproducible.")

        status, data = owner.req("POST", "/api/assignments", {
            "week": 3, "title": "Too big", "filename": "big.txt",
            "file_base64": base64.b64encode(b"a" * (8 * 1024 * 1024 + 1)).decode()})
        self.assertEqual(status, 413)

    # 6. Attendance: generate 26, mark, percentage correct, delete recalculates
    def test_06_timetable_and_attendance(self):
        admin = self.admin()
        status, data = admin.req("POST", "/api/admin/sessions/bulk", {
            "start_date": "2025-01-06", "start_time": "18:00", "end_time": "20:00", "location": "Lab A"})
        self.assertEqual(status, 201, data)
        _, sessions = admin.req("GET", "/api/sessions")
        self.assertEqual(len(sessions["sessions"]), 26)
        self.assertEqual(sessions["sessions"][0]["title"], content.LESSONS[0]["title"])
        import datetime as dt
        expected_last = (dt.date(2025, 1, 6) + dt.timedelta(weeks=25)).isoformat()
        self.assertEqual(sessions["sessions"][25]["date"], expected_last)
        self.assertEqual(admin.req("POST", "/api/admin/sessions/bulk", {
            "start_date": "2025-01-06", "start_time": "18:00", "end_time": "20:00"})[0], 409)

        student_client = Client(self.srv)
        student_client.login("student", "Student@123")
        student_row = self.student_id(admin, "student")
        s = sessions["sessions"]
        ids = [x["id"] for x in s]
        status, _ = admin.req("POST", f"/api/admin/sessions/{ids[0]}/attendance",
                              {"records": [{"user_id": student_row["id"], "status": "present"}]})
        self.assertEqual(status, 200)
        admin.req("POST", f"/api/admin/sessions/{ids[1]}/attendance",
                  {"records": [{"user_id": student_row["id"], "status": "late"}]})
        admin.req("POST", f"/api/admin/sessions/{ids[2]}/attendance",
                  {"records": [{"user_id": student_row["id"], "status": "absent"}]})

        _, mine = student_client.req("GET", "/api/sessions")
        att = mine["attendance"]
        self.assertEqual(att["held"], 26)
        self.assertEqual(att["attended"], 2)
        self.assertEqual(att["percent"], round(2 / 26 * 100, 1))
        self.assertTrue(att["below_required"])

        admin.req("DELETE", f"/api/admin/sessions/{ids[2]}")
        _, mine = student_client.req("GET", "/api/sessions")
        self.assertEqual(mine["attendance"]["held"], 25)
        self.assertEqual(mine["attendance"]["attended"], 2)
        self.assertEqual(mine["attendance"]["percent"], 8.0)

        status, _ = admin.req("POST", f"/api/admin/sessions/{ids[3]}/attendance", {"mark_all": "present"})
        self.assertEqual(status, 200)
        _, roster = admin.req("GET", f"/api/admin/sessions/{ids[3]}/attendance")
        self.assertTrue(all(r["status"] == "present" for r in roster["roster"]))

    # 7. Certificate blocked before eligibility, succeeds after, code format, prints alone
    def test_07_certificate_gate(self):
        client, user = self.new_student()
        status, data = client.req("POST", "/api/certificate/claim")
        self.assertEqual(status, 403)
        self.assertFalse(client.req("GET", "/api/certificate")[1]["eligible"])

        self.mark_all_progress(client)
        status, quizzes = client.req("GET", "/api/quizzes")
        for quiz in quizzes["quizzes"]:
            status, _ = take_quiz(client, self.srv, quiz["id"])
            self.assertEqual(status, 200)
        _, state = client.req("GET", "/api/certificate")
        self.assertTrue(state["eligible"])
        status, claim = client.req("POST", "/api/certificate/claim")
        self.assertEqual(status, 201)
        code = claim["certificate"]["code"]
        self.assertRegex(code, r"^PCSP-[0-9A-F]{8}$")
        self.assertEqual(claim["certificate"]["name"], user["name"])
        status, again = client.req("POST", "/api/certificate/claim")
        self.assertEqual(again["certificate"]["code"], code)

    # 8. Validation, conflicts, self-delete, CSRF guard, health
    def test_08_validation_and_safety(self):
        self.assertEqual(Client(self.srv).req("GET", "/healthz")[0], 200)
        client = Client(self.srv)
        self.assertEqual(client.req("POST", "/api/register",
                                    {"name": "Dup", "username": "student", "password": "Passw0rd!"})[0], 409)
        self.assertEqual(client.req("POST", "/api/register",
                                    {"name": "Short", "username": "shortpw1", "password": "abc"})[0], 400)
        self.assertEqual(client.req("PUT", "/api/progress", {"item_key": "w99", "completed": True})[0], 401)
        student = Client(self.srv)
        student.login("student", "Student@123")
        self.assertEqual(student.req("PUT", "/api/progress", {"item_key": "w99", "completed": True})[0], 400)
        admin = self.admin()
        me = admin.req("GET", "/api/me")[1]["user"]
        self.assertEqual(admin.req("DELETE", f"/api/admin/users/{me['id']}")[0], 400)
        # A form-style POST without JSON is refused (cross-site form protection)
        request = urllib.request.Request(self.srv.base + "/api/logout", data=b"x=1", method="POST",
                                         headers={"Content-Type": "application/x-www-form-urlencoded",
                                                  "Cookie": f"pcsp_sid={student.cookie}"})
        with self.assertRaises(urllib.error.HTTPError) as caught:
            urllib.request.urlopen(request, timeout=10)
        self.assertEqual(caught.exception.code, 415)

    # 9. Admin user management: create, reset, delete (and data removal)
    def test_09_admin_user_management(self):
        admin = self.admin()
        name = "mgr" + secrets.token_hex(3)
        status, data = admin.req("POST", "/api/admin/users",
                                 {"name": "Managed", "username": name, "password": "Managed1!", "role": "student"})
        self.assertEqual(status, 201)
        uid = data["user"]["id"]
        self.assertEqual(admin.req("POST", "/api/admin/users",
                                   {"name": "Managed", "username": name, "password": "Managed1!"})[0], 409)
        target = Client(self.srv)
        self.assertEqual(target.login(name, "Managed1!"), 200)
        self.assertEqual(admin.req("POST", f"/api/admin/users/{uid}/reset", {"password": "NewPass123"})[0], 200)
        self.assertEqual(target.req("GET", "/api/me")[0], 401)
        self.assertEqual(Client(self.srv).login(name, "NewPass123"), 200)
        self.assertEqual(admin.req("DELETE", f"/api/admin/users/{uid}")[0], 200)
        self.assertEqual(Client(self.srv).login(name, "NewPass123"), 401)


class LibraryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.srv = Server(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.srv.stop()
        cls.tmp.cleanup()

    def test_01_projects_seeded(self):
        client = Client(self.srv)
        client.login("student", "Student@123")
        status, data = client.req("GET", "/api/projects")
        self.assertEqual(status, 200)
        self.assertEqual(len(data["projects"]), 7)
        self.assertTrue(all(p["deliverables"] and p["skills"] for p in data["projects"]))

    def test_02_library_seeded_with_videos_materials_links(self):
        client = Client(self.srv)
        client.login("student", "Student@123")
        _, data = client.req("GET", "/api/resources")
        kinds = [r["kind"] for r in data["resources"]]
        # Only the two verified lesson pages are seeded as videos; no search-results links
        videos = [r for r in data["resources"] if r["kind"] == "video"]
        self.assertEqual(len(videos), 2)
        self.assertTrue(all("search_query" not in r["url"] for r in videos))
        self.assertGreaterEqual(kinds.count("material"), 8)
        self.assertGreaterEqual(kinds.count("link"), 5)

    def test_03_admin_adds_youtube_video_and_student_sees_it(self):
        admin = Client(self.srv)
        admin.login("admin", "Admin@123")
        status, data = admin.req("POST", "/api/admin/resources", {
            "kind": "video", "title": "Wireshark basics walkthrough", "week": 3,
            "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"})
        self.assertEqual(status, 201, data)
        student = Client(self.srv)
        student.login("student", "Student@123")
        _, listing = student.req("GET", "/api/resources")
        self.assertTrue(any(r["title"] == "Wireshark basics walkthrough" for r in listing["resources"]))
        self.assertEqual(student.req("POST", "/api/admin/resources", {"kind": "link", "title": "Nope", "url": "https://example.com"})[0], 403)

    def test_04_unsafe_or_incomplete_resources_rejected(self):
        admin = Client(self.srv)
        admin.login("admin", "Admin@123")
        bad = [
            {"kind": "link", "title": "Evil link", "url": "javascript:alert(1)"},
            {"kind": "video", "title": "No link here", "url": ""},
            {"kind": "podcast", "title": "Wrong kind", "url": "https://example.com/x"},
            {"kind": "material", "title": "Empty material", "body": "", "url": ""},
            {"kind": "material", "title": "Bad module", "body": "notes", "module_slug": "nonexistent"},
        ]
        for payload in bad:
            status, data = admin.req("POST", "/api/admin/resources", payload)
            self.assertEqual(status, 400, payload)

    def test_05_admin_can_delete_resource(self):
        admin = Client(self.srv)
        admin.login("admin", "Admin@123")
        _, created = admin.req("POST", "/api/admin/resources",
                               {"kind": "material", "title": "Temporary note", "body": "to delete"})
        rid = created["resource"]["id"]
        self.assertEqual(admin.req("DELETE", f"/api/admin/resources/{rid}")[0], 200)
        self.assertEqual(admin.req("DELETE", f"/api/admin/resources/{rid}")[0], 404)

    def test_06_csp_allows_only_youtube_frames_and_quiz_review_has_options(self):
        req = urllib.request.Request(self.srv.base + "/healthz")
        with urllib.request.urlopen(req, timeout=5) as resp:
            csp = resp.headers.get("Content-Security-Policy")
        self.assertIn("frame-src https://www.youtube-nocookie.com", csp)
        client = Client(self.srv)
        client.login("student", "Student@123")
        _, quizzes = client.req("GET", "/api/quizzes")
        qid = quizzes["quizzes"][1]["id"]
        _, result = take_quiz(client, self.srv, qid, wrong=True)
        self.assertIn("options", result["review"][0])
        self.assertEqual(len(result["review"][0]["options"]), 4)
        self.assertEqual(result["score"], 0)


class CareerTrackTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.srv = Server(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.srv.stop()
        cls.tmp.cleanup()

    def test_01_five_tracks_with_all_levels(self):
        client = Client(self.srv)
        client.login("student", "Student@123")
        _, data = client.req("GET", "/api/content")
        keys = [t["key"] for t in data["tracks"]]
        self.assertEqual(keys, ["it_os", "networking", "soc", "sec_eng", "grc", "osint", "github"])
        self.assertGreaterEqual(len(data["courses"]), 50)
        for track in keys:
            levels = {c["level"] for c in data["courses"] if c["track"] == track}
            self.assertEqual(levels, {"beginner", "intermediate", "advanced"}, track)
        self.assertTrue(all(c["key"].startswith("k") and c["topics"] for c in data["courses"]))

    def test_02_course_progress_toggles_and_rejects_unknown(self):
        client, _ = self.new_client()
        _, data = client.req("GET", "/api/content")
        key = data["courses"][0]["key"]
        status, prog = client.req("PUT", "/api/progress", {"item_key": key, "completed": True})
        self.assertEqual(status, 200)
        self.assertEqual(prog["courses_done"], 1)
        self.assertEqual(prog["percent"], 0)  # course progress does not change the 32-item programme percent
        self.assertEqual(client.req("PUT", "/api/progress", {"item_key": "k99999", "completed": True})[0], 400)
        self.assertEqual(client.req("PUT", "/api/progress", {"item_key": "k0", "completed": True})[0], 400)

    def new_client(self):
        client = Client(self.srv)
        username = "crs" + secrets.token_hex(3)
        status, data = client.req("POST", "/api/register",
                                  {"name": "Course Tester", "username": username, "password": "Passw0rd!"})
        self.assertEqual(status, 201)
        return client, data["user"]


class BilingualTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.srv = Server(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.srv.stop()
        cls.tmp.cleanup()

    def test_01_urdu_fields_present_for_content(self):
        client = Client(self.srv)
        client.login("student", "Student@123")
        _, data = client.req("GET", "/api/content")
        self.assertTrue(all(m.get("title_ur") for m in data["modules"]))
        self.assertTrue(all(t.get("title_ur") for t in data["tracks"]))
        self.assertTrue(all(l.get("title_ur") for l in data["lessons"]))
        self.assertTrue(all(c.get("title_ur") and c.get("summary_ur") for c in data["courses"]))
        self.assertEqual(data["modules"][0]["title_ur"], "سائبر سیکیورٹی کی بنیادیں")

    def test_02_search_results_page_is_not_accepted_as_video(self):
        admin = Client(self.srv)
        admin.login("admin", "Admin@123")
        status, data = admin.req("POST", "/api/admin/resources", {
            "kind": "video", "title": "Search page", "week": 2,
            "url": "https://www.youtube.com/results?search_query=wireshark"})
        self.assertEqual(status, 400, data)
        status, data = admin.req("POST", "/api/admin/resources", {
            "kind": "video", "title": "Specific video", "week": 2,
            "url": "https://youtu.be/dQw4w9WgXcQ"})
        self.assertEqual(status, 201, data)

    def test_03_urdu_projects_and_resources_titles(self):
        client = Client(self.srv)
        client.login("student", "Student@123")
        _, projects = client.req("GET", "/api/projects")
        self.assertTrue(all(p.get("title_ur") for p in projects["projects"]))
        _, res = client.req("GET", "/api/resources")
        material = next(r for r in res["resources"] if r["title"] == "Linux command cheat sheet")
        self.assertEqual(material["title_ur"], "لینکس کمانڈز کی فہرست")


class ExtrasTests(unittest.TestCase):
    """CTF arena, badges, certificate verification, events, and live news from a local feed."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.feed_body = (b'<?xml version="1.0"?><rss version="2.0"><channel><title>Test Advisories</title>'
                         b'<item><title>Test advisory: exploited VPN flaw</title>'
                         b'<link>https://example.org/advisory/1</link>'
                         b'<pubDate>Mon, 14 Dec 2026 09:00:00 GMT</pubDate></item>'
                         b'<item><title>Bad link item</title><link>javascript:alert(1)</link></item>'
                         b'</channel></rss>')
        feed_body = cls.feed_body

        class FeedHandler(BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(200)
                self.send_header("Content-Type", "application/rss+xml")
                self.send_header("Content-Length", str(len(feed_body)))
                self.end_headers()
                self.wfile.write(feed_body)

            def log_message(self, *args):
                pass

        cls.feed_server = ThreadingHTTPServer(("127.0.0.1", 0), FeedHandler)
        threading.Thread(target=cls.feed_server.serve_forever, daemon=True).start()
        feed_url = f"http://127.0.0.1:{cls.feed_server.server_address[1]}/feed.xml"
        cls.srv = Server(cls.tmp.name, {"NEWS_FEEDS": feed_url, "NEWS_REFRESH_MINUTES": "0"})

    @classmethod
    def tearDownClass(cls):
        cls.srv.stop()
        cls.feed_server.shutdown()
        cls.tmp.cleanup()

    def student(self):
        client = Client(self.srv)
        username = "ext" + secrets.token_hex(3)
        status, data = client.req("POST", "/api/register",
                                  {"name": "Ext Tester", "username": username, "password": "Passw0rd!"})
        self.assertEqual(status, 201)
        return client, data["user"]

    def test_01_ctf_flags_correct_wrong_repeat_and_leaderboard(self):
        client, user = self.student()
        _, data = client.req("GET", "/api/ctf")
        self.assertEqual(len(data["challenges"]), 8)
        self.assertNotIn("flag_sha256", data["challenges"][0])
        first = data["challenges"][0]["id"]
        self.assertEqual(client.req("POST", f"/api/ctf/{first}/submit", {"flag": "VC{wrong}"})[1]["correct"], False)
        status, ok = client.req("POST", f"/api/ctf/{first}/submit", {"flag": "VC{BASE64_IS_NOT_ENCRYPTION}"})
        self.assertEqual(status, 200)
        self.assertTrue(ok["correct"])
        self.assertEqual(ok["points_awarded"], 50)
        again = client.req("POST", f"/api/ctf/{first}/submit", {"flag": "VC{BASE64_IS_NOT_ENCRYPTION}"})[1]
        self.assertTrue(again["already_solved"])
        self.assertEqual(again["points_awarded"], 0)
        _, mine = client.req("GET", "/api/ctf")
        self.assertEqual(mine["points"], 50)
        _, board = client.req("GET", "/api/ctf/leaderboard")
        self.assertTrue(any(x["name"] == "Ext Tester" for x in board["leaders"]))

    def test_02_every_seeded_challenge_has_a_working_answer(self):
        # Answers are checked against the seed data, so every challenge is solvable.
        client, _ = self.student()
        import hashlib
        _, data = client.req("GET", "/api/ctf")
        for ch, source in zip(data["challenges"], content.CTF_CHALLENGES):
            self.assertEqual(ch["slug"], source["slug"])
            status, r = client.req("POST", f"/api/ctf/{ch['id']}/submit", {"flag": source["flag"]})
            self.assertTrue(r["correct"], source["slug"])
        # The log triage answer is the IP with the most failures
        import collections
        fails = collections.Counter(line.split(" from ")[1].split()[0]
                                    for line in content.CTF_CHALLENGES[1]["artifact"].splitlines()
                                    if "Failed password" in line)
        self.assertEqual(fails.most_common(1)[0][0], "203.0.113.45")
        self.assertEqual(content.CTF_CHALLENGES[3]["flag"], "VC{sunshine}")
        self.assertEqual(hashlib.md5(b"sunshine").hexdigest() in content.CTF_CHALLENGES[3]["artifact"], True)

    def test_03_badges_follow_weekly_completion(self):
        client, _ = self.student()
        _, before = client.req("GET", "/api/badges")
        self.assertEqual(before["total"], 26 + 6 + 7 + 1 + 3)
        self.assertEqual(before["earned"], 0)
        client.req("PUT", "/api/progress", {"item_key": "w7", "completed": True})
        _, after = client.req("GET", "/api/badges")
        earned = {b["id"] for b in after["badges"] if b["earned"]}
        self.assertEqual(earned, {"week-7"})
        client.req("PUT", "/api/progress", {"item_key": "w7", "completed": False})
        self.assertEqual(client.req("GET", "/api/badges")[1]["earned"], 0)

    def test_04_certificate_verification_public_and_share_ready(self):
        client, user = self.student()
        admin = Client(self.srv)
        admin.login("admin", "Admin@123")
        status, issued = admin.req("POST", f"/api/admin/users/{user['id']}/certificate")
        self.assertEqual(status, 200)
        code = issued["certificate"]["code"]
        anon = Client(self.srv)  # no login: verification is public
        status, v = anon.req("GET", f"/api/verify/{code}")
        self.assertEqual(status, 200)
        self.assertTrue(v["valid"])
        self.assertEqual(v["name"], "Ext Tester")
        self.assertEqual(anon.req("GET", "/api/verify/PCSP-00000000")[0], 404)
        self.assertEqual(anon.req("GET", "/api/verify/not-a-code")[0], 404)
        _, badges = client.req("GET", "/api/badges")
        self.assertTrue(next(b for b in badges["badges"] if b["id"] == "cert")["earned"])

    def test_05_events_admin_only_and_validated(self):
        admin = Client(self.srv)
        admin.login("admin", "Admin@123")
        status, data = admin.req("POST", "/api/admin/events", {
            "kind": "ctf", "title": "Campus CTF night", "starts_on": "2027-05-01",
            "url": "https://example.org/ctf"})
        self.assertEqual(status, 201, data)
        eid = data["event"]["id"]
        student, _ = self.student()
        self.assertEqual(student.req("POST", "/api/admin/events", {"kind": "ctf", "title": "Nope"})[0], 403)
        self.assertEqual(admin.req("POST", "/api/admin/events", {
            "kind": "ctf", "title": "Bad link", "url": "javascript:alert(1)"})[0], 400)
        _, listing = student.req("GET", "/api/events")
        self.assertGreaterEqual(len(listing["events"]), 7)
        self.assertEqual(admin.req("DELETE", f"/api/admin/events/{eid}")[0], 200)

    def test_06_live_news_from_feed_and_unsafe_items_dropped(self):
        admin = Client(self.srv)
        admin.login("admin", "Admin@123")
        status, refreshed = admin.req("POST", "/api/admin/news/refresh")
        self.assertEqual(status, 200)
        self.assertTrue(refreshed["feeds"][0]["ok"], refreshed)
        student, _ = self.student()
        _, news = student.req("GET", "/api/news")
        titles = [n["title"] for n in news["items"]]
        self.assertIn("Test advisory: exploited VPN flaw", titles)
        self.assertNotIn("Bad link item", titles)
        self.assertIsNotNone(news["status"]["last_refresh"])
        # Students see feed health without internal error details
        self.assertNotIn("url", news["status"]["feeds"][0])

    def test_07_unreachable_feed_is_reported_not_fatal(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        srv = Server(tmp.name, {"NEWS_FEEDS": "http://127.0.0.1:9/none.xml", "NEWS_REFRESH_MINUTES": "0"})
        try:
            admin = Client(srv)
            admin.login("admin", "Admin@123")
            status, data = admin.req("POST", "/api/admin/news/refresh")
            self.assertEqual(status, 200)
            self.assertFalse(data["feeds"][0]["ok"])
            self.assertEqual(data["feeds"][0]["items"], 0)
        finally:
            srv.stop()


class VideoBulkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.srv = Server(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.srv.stop()
        cls.tmp.cleanup()

    def test_01_bulk_links_accepted_rejected_and_replaced(self):
        admin = Client(self.srv)
        admin.login("admin", "Admin@123")
        status, data = admin.req("POST", "/api/admin/videos/bulk", {"lines": [
            "5 | https://youtu.be/dQw4w9WgXcQ | OSI walkthrough",
            "6 | https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "7 | https://www.youtube.com/results?search_query=dns",
            "27 | https://youtu.be/dQw4w9WgXcQ",
            "8 | javascript:alert(1)",
            "nonsense",
        ]})
        self.assertEqual(status, 200, data)
        self.assertEqual(data["saved"], 2)
        self.assertEqual([r["ok"] for r in data["results"]], [True, True, False, False, False, False])
        self.assertIn(6, data["covered_weeks"])
        self.assertNotIn(7, data["covered_weeks"])
        # Re-pasting week 5 replaces its video rather than adding a second one
        admin.req("POST", "/api/admin/videos/bulk", {"lines": ["5 | https://youtu.be/aaaaaaaaaaa | Replaced"]})
        _, res = admin.req("GET", "/api/resources")
        week5 = [r for r in res["resources"] if r["kind"] == "video" and r["week"] == 5]
        self.assertEqual(len(week5), 1)
        self.assertEqual(week5[0]["title"], "Replaced")
        student = Client(self.srv)
        student.login("student", "Student@123")
        self.assertEqual(student.req("POST", "/api/admin/videos/bulk", {"lines": ["1 | https://youtu.be/x"]})[0], 403)


class SeedingTests(unittest.TestCase):
    def test_restart_does_not_duplicate_and_deletions_stick(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        srv = Server(tmp.name)
        admin = Client(srv)
        admin.login("admin", "Admin@123")
        _, res = admin.req("GET", "/api/resources")
        first = len(res["resources"])
        channel = next(r for r in res["resources"] if r["title"].startswith("Channel: NetworkChuck"))
        self.assertEqual(admin.req("DELETE", f"/api/admin/resources/{channel['id']}")[0], 200)
        srv.stop(keep_db=True)
        srv = Server(tmp.name, db=(srv.db_url, srv.db_name))
        try:
            admin = Client(srv)
            admin.login("admin", "Admin@123")
            _, res = admin.req("GET", "/api/resources")
            self.assertEqual(len(res["resources"]), first - 1)
            self.assertFalse(any(r["title"].startswith("Channel: NetworkChuck") for r in res["resources"]))
            self.assertTrue(any(r["title"].startswith("Channel: Professor Messer") for r in res["resources"]))
        finally:
            srv.stop()


class ProfessionalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.srv = Server(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.srv.stop()
        cls.tmp.cleanup()

    def new_student(self):
        client = Client(self.srv)
        username = "pro" + secrets.token_hex(3)
        status, data = client.req("POST", "/api/register",
                                  {"name": "Pro Learner", "username": username, "password": "Passw0rd!"})
        self.assertEqual(status, 201)
        return client, data["user"]

    def test_01_track_certificate_issued_only_when_whole_track_complete(self):
        client, _ = self.new_student()
        _, content_data = client.req("GET", "/api/content")
        osint = [c for c in content_data["courses"] if c["track"] == "osint"]
        self.assertEqual(len(osint), 6)
        for course in osint[:-1]:
            client.req("PUT", "/api/progress", {"item_key": course["key"], "completed": True})
        _, cert = client.req("GET", "/api/certificate")
        self.assertEqual(cert["track_certificates"], [])
        self.assertEqual(cert["transcript"]["completed"].__len__(), 5)
        client.req("PUT", "/api/progress", {"item_key": osint[-1]["key"], "completed": True})
        _, cert = client.req("GET", "/api/certificate")
        self.assertEqual(len(cert["track_certificates"]), 1)
        tc = cert["track_certificates"][0]
        self.assertEqual(tc["track"], "osint")
        self.assertRegex(tc["code"], r"^PCSP-[0-9A-F]{8}$")
        anon = Client(self.srv)
        status, v = anon.req("GET", f"/api/verify/{tc['code']}")
        self.assertEqual(status, 200)
        self.assertEqual(v["type"], "track")
        self.assertEqual(v["track_title"], "OSINT & Dark Web Intelligence")

    def test_02_admin_edits_lesson_and_course_lines(self):
        admin = Client(self.srv)
        admin.login("admin", "Admin@123")
        status, data = admin.req("PUT", "/api/admin/lessons/3", {
            "title": "OSI and TCP/IP (edited)", "topics": ["Layer one", "Layer two", "Encapsulation"],
            "lab_task": "Capture traffic and label layers.", "evidence": "Annotated capture."})
        self.assertEqual(status, 200, data)
        student, _ = self.new_student()
        _, content_data = student.req("GET", "/api/content")
        lesson = next(l for l in content_data["lessons"] if l["week"] == 3)
        self.assertEqual(lesson["title"], "OSI and TCP/IP (edited)")
        self.assertEqual(lesson["topics"], ["Layer one", "Layer two", "Encapsulation"])
        self.assertEqual(admin.req("PUT", "/api/admin/lessons/3", {"title": "x"})[0], 400)
        course = content_data["courses"][0]
        status, _ = admin.req("PUT", f"/api/admin/courses/{course['key'][1:]}", {
            "title": course["title"], "summary": "Edited summary line.", "topics": ["One", "Two"],
            "hands_on": "Edited hands-on task."})
        self.assertEqual(status, 200)
        _, after = student.req("GET", "/api/content")
        edited = next(c for c in after["courses"] if c["key"] == course["key"])
        self.assertEqual(edited["summary"], "Edited summary line.")
        self.assertEqual(student.req("PUT", "/api/admin/lessons/3", {"title": "No way"})[0], 403)

    def test_03_admin_adds_and_removes_ctf_challenge_live(self):
        admin = Client(self.srv)
        admin.login("admin", "Admin@123")
        status, data = admin.req("POST", "/api/admin/ctf", {
            "title": "Hidden Header Trick", "category": "Web", "difficulty": "easy", "points": 60,
            "scenario": "Find the flag hidden in the response headers of this request.",
            "artifact": "X-Flag: VC{headers_are_data_too}", "hint": "Look at every header.",
            "flag": "VC{headers_are_data_too}"})
        self.assertEqual(status, 201, data)
        student, _ = self.new_student()
        _, board = student.req("GET", "/api/ctf")
        added = next(c for c in board["challenges"] if c["title"] == "Hidden Header Trick")
        self.assertNotIn("flag_sha256", added)
        self.assertTrue(student.req("POST", f"/api/ctf/{added['id']}/submit",
                                    {"flag": "VC{headers_are_data_too}"})[1]["correct"])
        self.assertEqual(student.req("POST", "/api/admin/ctf", {"title": "No"})[0], 403)
        self.assertEqual(admin.req("DELETE", f"/api/admin/ctf/{added['id']}")[0], 200)

    def test_04_certificate_transcript_lists_completed_courses(self):
        client, _ = self.new_student()
        _, content_data = client.req("GET", "/api/content")
        first = content_data["courses"][0]["key"]
        client.req("PUT", "/api/progress", {"item_key": first, "completed": True})
        _, cert = client.req("GET", "/api/certificate")
        self.assertEqual(cert["transcript"]["total"], len(content_data["courses"]))
        self.assertEqual([c["key"] for c in cert["transcript"]["completed"]], [first])


class AccountsAndDataTests(unittest.TestCase):
    """Email enrolment, Gmail and GitHub sign-in (against a local stand-in), CSV export, verification."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        fake_port = free_port()

        class Provider(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def _send(self, payload):
                body = json.dumps(payload).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def do_POST(self):
                length = int(self.headers.get("Content-Length") or 0)
                self.rfile.read(length)
                self._send({"access_token": "tok-" + self.path.split("/")[1]})

            def do_GET(self):
                token = self.headers.get("Authorization", "")
                if self.path == "/github/userinfo":
                    return self._send({"id": 777, "login": "octo-cat", "name": "Octo Cat"}) if token else self.send_error(401)
                if self.path == "/github/emails":
                    return self._send([{"email": "octo@example.com", "primary": True, "verified": True}])
                if self.path == "/google/userinfo":
                    return self._send({"sub": "g-123", "email": "ada@example.com", "email_verified": True,
                                       "name": "Ada Lovelace"})
                self.send_error(404)

        cls.provider = ThreadingHTTPServer(("127.0.0.1", fake_port), Provider)
        threading.Thread(target=cls.provider.serve_forever, daemon=True).start()
        cls.srv = Server(cls.tmp.name, {
            "GITHUB_CLIENT_ID": "gh-id", "GITHUB_CLIENT_SECRET": "gh-secret",
            "GOOGLE_CLIENT_ID": "g-id", "GOOGLE_CLIENT_SECRET": "g-secret",
            "OAUTH_TEST_HOST": f"http://127.0.0.1:{fake_port}"})

    @classmethod
    def tearDownClass(cls):
        cls.srv.stop()
        cls.provider.shutdown()
        cls.tmp.cleanup()

    def opener(self):
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *args, **kwargs):
                return None
        return urllib.request.build_opener(NoRedirect)

    def oauth_start(self, provider):
        try:
            self.opener().open(self.srv.base + f"/api/oauth/{provider}/start", timeout=10)
        except urllib.error.HTTPError as err:
            self.assertEqual(err.code, 302)
            location = err.headers["Location"]
            state_cookie = next(v for v in err.headers.get_all("Set-Cookie") if v.startswith("pcsp_oauth="))
            return location, state_cookie.split(";")[0].split("=", 1)[1]
        self.fail("expected a redirect")

    def oauth_finish(self, provider, state, code="abc", cookie=None):
        url = self.srv.base + f"/api/oauth/{provider}/callback?" + urllib.parse.urlencode({"code": code, "state": state})
        req = urllib.request.Request(url, headers={"Cookie": f"pcsp_oauth={cookie or state}"})
        try:
            self.opener().open(req, timeout=10)
        except urllib.error.HTTPError as err:
            session = next((v.split(";")[0].split("=", 1)[1] for v in err.headers.get_all("Set-Cookie")
                            if v.startswith("pcsp_sid=")), None)
            return err.code, err.headers.get("Location", ""), session
        self.fail("expected a redirect")

    def test_01_github_sign_in_creates_enrolled_account_once(self):
        location, state = self.oauth_start("github")
        self.assertIn("/github/authorize", location)  # the test stand-in serves the provider's authorise page
        self.assertIn("client_id=gh-id", location)
        self.assertIn(f"state={state}", location)
        code, where, session = self.oauth_finish("github", state)
        self.assertEqual(code, 302)
        self.assertTrue(where.endswith("/#/dashboard"), where)
        self.assertIsNotNone(session)
        me = Client(self.srv)
        me.cookie = session
        status, account = me.req("GET", "/api/account")
        self.assertEqual(status, 200)
        self.assertEqual(account["user"]["email"], "octo@example.com")
        self.assertEqual(account["linked_accounts"], ["github"])
        self.assertIsNotNone(account["enrollment"])
        self.assertEqual(account["enrollment"]["source"], "github")
        first_id = account["user"]["id"]
        # signing in again returns the same account, not a copy
        location, state = self.oauth_start("github")
        _, _, session2 = self.oauth_finish("github", state)
        again = Client(self.srv)
        again.cookie = session2
        self.assertEqual(again.req("GET", "/api/me")[1]["user"]["id"], first_id)

    def test_02_google_sign_in_links_existing_account_with_same_email(self):
        existing = Client(self.srv)
        status, data = existing.req("POST", "/api/register", {
            "name": "Ada Existing", "username": "ada" + secrets.token_hex(2),
            "password": "Passw0rd!", "email": "ADA@example.com"})
        self.assertEqual(status, 201, data)
        existing_id = data["user"]["id"]
        location, state = self.oauth_start("google")
        self.assertIn("/google/authorize", location)
        _, _, session = self.oauth_finish("google", state)
        linked = Client(self.srv)
        linked.cookie = session
        self.assertEqual(linked.req("GET", "/api/me")[1]["user"]["id"], existing_id)

    def test_03_bad_or_missing_state_is_refused(self):
        location, real_state = self.oauth_start("github")
        code, where, session = self.oauth_finish("github", "forged-state", cookie=real_state)
        self.assertIn("error=state", where)
        self.assertIsNone(session)

    def test_04_sign_in_options_listed_only_when_configured(self):
        status, data = Client(self.srv).req("GET", "/api/oauth/providers")
        self.assertEqual(status, 200)
        self.assertEqual({p["id"] for p in data["providers"]}, {"github", "google"})
        self.assertEqual(Client(self.srv).req("GET", "/api/oauth/unknown/start")[0], 404)

    def test_05_email_is_validated_and_unique_and_enrolment_is_recorded(self):
        client = Client(self.srv)
        bad = client.req("POST", "/api/register", {"name": "Bad Mail", "username": "badmail1",
                                                    "password": "Passw0rd!", "email": "not-an-email"})
        self.assertEqual(bad[0], 400)
        name = "mail" + secrets.token_hex(3)
        status, data = client.req("POST", "/api/register", {"name": "Mail User", "username": name,
                                                             "password": "Passw0rd!", "email": "mail.user@example.com"})
        self.assertEqual(status, 201)
        dup = Client(self.srv).req("POST", "/api/register", {"name": "Dup Mail", "username": "dupmail" + secrets.token_hex(2),
                                                             "password": "Passw0rd!", "email": "MAIL.USER@example.com"})
        self.assertEqual(dup[0], 409)
        _, account = client.req("GET", "/api/account")
        self.assertEqual(account["enrollment"]["source"], "form")
        self.assertEqual(account["user"]["email"], "mail.user@example.com")

    def test_06_admin_exports_every_learner_as_csv(self):
        admin = Client(self.srv)
        admin.login("admin", "Admin@123")
        status, raw = admin.req("GET", "/api/admin/export/users.csv", raw=True)
        self.assertEqual(status, 200)
        text = raw.decode("utf-8")
        self.assertTrue(text.startswith("id,name,username,email,role"))
        self.assertIn("octo@example.com", text)
        student = Client(self.srv)
        student.login("student", "Student@123")
        self.assertEqual(student.req("GET", "/api/admin/export/users.csv")[0], 403)

    def test_07_certificate_carries_ceo_signatory_and_verifies_publicly(self):
        client = Client(self.srv)
        username = "cert" + secrets.token_hex(3)
        status, data = client.req("POST", "/api/register", {"name": "Cert Holder", "username": username,
                                                             "password": "Passw0rd!"})
        admin = Client(self.srv)
        admin.login("admin", "Admin@123")
        status, issued = admin.req("POST", f"/api/admin/users/{data['user']['id']}/certificate")
        code = issued["certificate"]["code"]
        _, cert = client.req("GET", "/api/certificate")
        self.assertEqual(cert["signatory"]["name"], "Ahmed Ali")
        self.assertEqual(cert["signatory"]["title"], "Chief Executive Officer")
        self.assertEqual(cert["signatory"]["organisation"], "Eclipox")
        status, v = Client(self.srv).req("GET", f"/api/verify/{code}")
        self.assertEqual(status, 200)
        self.assertEqual(v["signatory"]["name"], "Ahmed Ali")
        self.assertEqual(v["issuer"], "VigilCore Academy")

    def test_08_signature_image_and_guides_are_served(self):
        with urllib.request.urlopen(self.srv.base + "/signature.png", timeout=10) as resp:
            self.assertEqual(resp.headers.get_content_type(), "image/png")
            self.assertGreater(len(resp.read()), 1000)
        with urllib.request.urlopen(self.srv.base + "/docs/TRAINING_GUIDE.md", timeout=10) as resp:
            body = resp.read().decode("utf-8")
            self.assertIn("Training Guide", body)
            self.assertNotIn("VC{", body)  # CTF flags must never appear in the guide


class ProductionTests(unittest.TestCase):
    def test_production_mode_and_restart_persistence(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        prod_pw = "Prod-Admin-2026!"
        env = {"PRODUCTION": "1", "ADMIN_PASSWORD": prod_pw, "COOKIE_SECURE": "1"}
        srv = Server(tmp.name, env)
        try:
            # Default and demo logins must not work
            self.assertEqual(Client(srv).login("admin", "Admin@123"), 401)
            self.assertEqual(Client(srv).login("student", "Student@123"), 401)
            admin = Client(srv)
            self.assertEqual(admin.login("admin", prod_pw), 200)
            status, _ = admin.req("GET", "/api/me")
            self.assertEqual(status, 200)
            name = "prod" + secrets.token_hex(3)
            status, data = Client(srv).req("POST", "/api/register",
                                           {"name": "Prod Student", "username": name, "password": "Passw0rd!"})
            self.assertEqual(status, 201)
            student = Client(srv)
            student.login(name, "Passw0rd!")
            student.req("PUT", "/api/progress", {"item_key": "w2", "completed": True})
        finally:
            srv.stop(keep_db=True)

        # Restart with the same data directory and database: data survives, admin password still from env
        srv2 = Server(tmp.name, env, db=(srv.db_url, srv.db_name))
        try:
            self.assertEqual(Client(srv2).login("admin", prod_pw), 200)
            again = Client(srv2)
            self.assertEqual(again.login(name, "Passw0rd!"), 200)
            _, progress = again.req("GET", "/api/progress")
            self.assertTrue(progress["items"]["w2"])
        finally:
            srv2.stop()

    def test_production_refuses_to_start_without_admin_password(self):
        if not TEST_DB_BASE:
            self.skipTest("set TEST_DATABASE_URL to a PostgreSQL server to run the tests")
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        url, name = create_test_database()
        self.addCleanup(drop_test_database, name)
        env = {k: v for k, v in os.environ.items() if k != "ADMIN_PASSWORD"}
        env.update({"PRODUCTION": "1", "DATA_DIR": tmp.name, "PORT": str(free_port()),
                    "HOST": "127.0.0.1", "DATABASE_URL": url})
        result = subprocess.run([sys.executable, str(ROOT / "server.py")], env=env,
                                capture_output=True, text=True, timeout=30)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ADMIN_PASSWORD", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
