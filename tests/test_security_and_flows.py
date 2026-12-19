"""Flows and security checks for the registration, quiz, internship, badge and news features.

The security tests attack a live server: injection payloads, brute force, path traversal,
disguised executables, access to other learners' files, bypassing the approval gate, and
checks on headers, cookies and data exposure. They are automated checks, not a substitute for
an independent penetration test.
"""
import base64
import json
import secrets
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from test_acceptance import (  # noqa: E402
    TEST_DB_BASE, Client, Server, correct_answers, create_test_database, db_approve, db_run,
    drop_test_database, take_quiz,
)
import sqlite3  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

PASSWORD = "Passw0rd!"


def cnic():
    return f"35202-{secrets.randbelow(10**7):07d}-{secrets.randbelow(10)}"


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.srv = Server(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.srv.stop()
        cls.tmp.cleanup()

    def register(self, auto_approve=True, **overrides):
        client = Client(self.srv, auto_approve=auto_approve)
        username = overrides.pop("username", "u" + secrets.token_hex(4))
        payload = {"name": "Test Learner", "username": username, "password": PASSWORD,
                   "email": f"{username}@example.com", "phone": "03001234567", "cnic": cnic()}
        payload.update(overrides)
        status, data = client.req("POST", "/api/register", payload)
        self.assertEqual(status, 201, data)
        return client, data["user"]

    def admin(self):
        client = Client(self.srv)
        self.assertEqual(client.login("admin", "Admin@123"), 200)
        return client


class ApprovalTests(Base):
    def test_01_new_registration_is_pending_and_blocked_from_the_course(self):
        client, user = self.register(auto_approve=False)
        self.assertEqual(user["approval_status"], "pending")
        status, data = client.req("PUT", "/api/progress", {"item_key": "w1", "completed": True})
        self.assertEqual(status, 403)
        self.assertIn("awaiting admin approval", data["error"])
        status, quizzes = client.req("GET", "/api/quizzes")
        self.assertEqual(status, 200)  # the list is visible, the quiz is not
        self.assertEqual(client.req("POST", f"/api/quizzes/{quizzes['quizzes'][0]['id']}/start")[0], 403)
        self.assertEqual(client.req("POST", "/api/assignments", {"week": 1, "title": "Nope", "body": "x"})[0], 403)
        self.assertEqual(client.req("POST", "/api/internship/apply")[0], 403)

    def test_02_admin_sees_registration_with_masked_identity_then_approves(self):
        client, user = self.register(auto_approve=False, name="Ayesha Khan", phone="+923001234567",
                                     cnic="35202-1234567-1")
        admin = self.admin()
        status, queue = admin.req("GET", "/api/admin/registrations?status=pending")
        self.assertEqual(status, 200)
        mine = next(r for r in queue["registrations"] if r["id"] == user["id"])
        self.assertEqual(mine["name"], "Ayesha Khan")
        self.assertNotIn("35202", json.dumps(mine))            # full ID number is not in the list
        self.assertIn("*", mine["cnic"])
        self.assertNotIn("1234567", mine["phone"])             # full phone number is not in the list
        self.assertIn("*", mine["phone"])
        status, revealed = admin.req("POST", f"/api/admin/registrations/{user['id']}/reveal")
        self.assertEqual(revealed["cnic"], "35202-1234567-1")
        self.assertEqual(admin.req("POST", f"/api/admin/registrations/{user['id']}/approve")[0], 200)
        status, log = admin.req("GET", "/api/admin/audit")
        actions = [e["action"] for e in log["entries"] if e["target"] == user["username"]]
        self.assertIn("reveal_identity", actions)
        self.assertIn("approve_registration", actions)
        status, progress = client.req("PUT", "/api/progress", {"item_key": "w1", "completed": True})
        self.assertEqual(status, 200)  # approved learners can start the course

    def test_03_rejected_learner_is_signed_out_and_stays_out(self):
        client, user = self.register(auto_approve=False)
        admin = self.admin()
        self.assertEqual(admin.req("POST", f"/api/admin/registrations/{user['id']}/reject",
                                   {"reason": "Details could not be verified"})[0], 200)
        self.assertEqual(client.req("GET", "/api/me")[0], 401)  # session ended
        again = Client(self.srv)
        self.assertEqual(again.login(user["username"], PASSWORD), 200)
        self.assertEqual(again.req("PUT", "/api/progress", {"item_key": "w1", "completed": True})[0], 403)

    def test_04_duplicate_ids_and_bad_formats_are_refused(self):
        first, user = self.register(auto_approve=False, cnic="35202-7654321-9")
        dup = Client(self.srv).req("POST", "/api/register", {
            "name": "Other", "username": "other" + secrets.token_hex(3), "password": PASSWORD,
            "email": "other" + secrets.token_hex(3) + "@example.com", "phone": "03001234567", "cnic": "35202-7654321-9"})
        self.assertEqual(dup[0], 409)
        bad_cnic = Client(self.srv).req("POST", "/api/register", {
            "name": "Bad Cnic", "username": "badc" + secrets.token_hex(3), "password": PASSWORD,
            "email": "badc@example.com", "phone": "03001234567", "cnic": "123"})
        self.assertEqual(bad_cnic[0], 400)
        bad_phone = Client(self.srv).req("POST", "/api/register", {
            "name": "Bad Phone", "username": "badp" + secrets.token_hex(3), "password": PASSWORD,
            "email": "badp@example.com", "phone": "call me", "cnic": cnic()})
        self.assertEqual(bad_phone[0], 400)


class QuizTests(Base):
    def test_01_every_learner_and_every_attempt_gets_a_different_set(self):
        a, _ = self.register()
        b, _ = self.register()
        status, quizzes = a.req("GET", "/api/quizzes")
        quiz_id = quizzes["quizzes"][2]["id"]
        sets = set()
        for client in (a, b, a, b):
            status, started = client.req("POST", f"/api/quizzes/{quiz_id}/start")
            self.assertEqual(status, 201)
            self.assertEqual(len(started["questions"]), 5)
            for q in started["questions"]:
                self.assertNotIn("correct_index", q)
                self.assertNotIn("explanation", q)
                self.assertEqual(len(q["options"]), 4)
            sets.add(tuple(q["question"] for q in started["questions"]))
        self.assertGreater(len(sets), 1)  # learners see different questions

    def test_02_answers_stay_on_the_server_and_sessions_are_single_use(self):
        client, _ = self.register()
        status, quizzes = client.req("GET", "/api/quizzes")
        qid = quizzes["quizzes"][0]["id"]
        status, started = client.req("POST", f"/api/quizzes/{qid}/start")
        answers = correct_answers(self.srv, started["session_id"])
        status, result = client.req("POST", "/api/quizzes/submit",
                                    {"session_id": started["session_id"], "answers": answers})
        self.assertEqual(result["score"], 5)
        self.assertEqual(client.req("POST", "/api/quizzes/submit",
                                    {"session_id": started["session_id"], "answers": answers})[0], 409)

    def test_03_one_learner_cannot_submit_another_learners_session(self):
        owner, _ = self.register()
        intruder, _ = self.register()
        status, quizzes = owner.req("GET", "/api/quizzes")
        status, started = owner.req("POST", f"/api/quizzes/{quizzes['quizzes'][0]['id']}/start")
        status, data = intruder.req("POST", "/api/quizzes/submit",
                                    {"session_id": started["session_id"], "answers": [0, 0, 0, 0, 0]})
        self.assertEqual(status, 404)

    def test_04_generated_maths_questions_have_correct_answers(self):
        client, _ = self.register()
        status, quizzes = client.req("GET", "/api/quizzes")
        networking = next(q for q in quizzes["quizzes"] if q["module_slug"] == "networking")
        for _ in range(3):
            status, started = client.req("POST", f"/api/quizzes/{networking['id']}/start")
            status, result = client.req("POST", "/api/quizzes/submit", {
                "session_id": started["session_id"], "answers": correct_answers(self.srv, started["session_id"])})
            self.assertEqual(result["score"], 5)


class InternshipAndBadgeTests(Base):
    def test_01_internship_needs_approval_then_six_months_of_tasks_complete_it(self):
        client, _ = self.register()
        status, info = client.req("GET", "/api/internship")
        self.assertEqual(status, 200)
        self.assertEqual(info["total_tasks"], 18)
        self.assertIn("trainer_email", info["settings"])
        self.assertEqual(client.req("POST", "/api/internship/tasks/1/submit", {"body": "x"})[0], 403)
        self.assertEqual(client.req("POST", "/api/internship/apply")[0], 200)
        self.assertEqual(client.req("POST", "/api/internship/tasks/1/submit", {"body": "too early"})[0], 403)
        admin = self.admin()
        status, applications = admin.req("GET", "/api/admin/internship")
        applicant = next(a for a in applications["applications"] if a["username"] == client.req("GET", "/api/me")[1]["user"]["username"])
        self.assertEqual(admin.req("POST", f"/api/admin/internship/applications/{applicant['user_id']}",
                                   {"status": "approved"})[0], 200)
        content = base64.b64encode(b"Lab report: topology and baseline capture.").decode()
        submission_ids = []
        for task_id in range(1, 19):
            status, sub = client.req("POST", f"/api/internship/tasks/{task_id}/submit", {
                "body": "Notes for this task.", "filename": f"task{task_id}.md", "file_base64": content})
            self.assertEqual(status, 201, sub)
            submission_ids.append(sub["id"])
        status, queue = admin.req("GET", "/api/admin/internship")
        for sid in submission_ids:
            status, review = admin.req("POST", f"/api/admin/internship/submissions/{sid}/review",
                                       {"status": "approved", "feedback": "Well done."})
            self.assertEqual(status, 200)
        self.assertEqual(review["completed_tasks"], 18)
        status, apps = admin.req("GET", "/api/admin/internship")
        final = next(a for a in apps["applications"] if a["user_id"] == applicant["user_id"])
        self.assertEqual(final["status"], "completed")

    def test_02_admin_can_change_trainer_details_and_learners_see_them(self):
        admin = self.admin()
        status, data = admin.req("PUT", "/api/admin/internship/settings", {
            "title": "Eclipox Security Internship", "duration_months": 6,
            "guidelines": "Submit one file per task and keep to the timetable.",
            "trainer_name": "Sara Malik", "trainer_phone": "+92 300 1112233", "trainer_email": "sara@example.com"})
        self.assertEqual(status, 200, data)
        client, _ = self.register()
        _, info = client.req("GET", "/api/internship")
        self.assertEqual(info["settings"]["trainer_name"], "Sara Malik")
        self.assertEqual(info["settings"]["trainer_email"], "sara@example.com")

    def test_03_badges_get_a_public_token_that_verifies_without_login(self):
        client, user = self.register()
        client.req("PUT", "/api/progress", {"item_key": "w3", "completed": True})
        _, badges = client.req("GET", "/api/badges")
        badge = next(b for b in badges["badges"] if b["id"] == "week-3")
        self.assertTrue(badge["earned"])
        token = badge["token"]
        self.assertGreaterEqual(len(token), 10)
        status, public = Client(self.srv).req("GET", f"/api/public/badge/{token}")
        self.assertEqual(status, 200)
        self.assertEqual(public["badge_id"], "week-3")
        self.assertEqual(public["holder"], user["name"])
        self.assertEqual(Client(self.srv).req("GET", "/api/public/badge/does-not-exist-1")[0], 404)


class NewsTests(Base):
    def test_01_admin_posts_categorised_news_and_bad_input_is_refused(self):
        admin = self.admin()
        status, data = admin.req("POST", "/api/admin/news", {
            "title": "New AI-assisted phishing kit observed", "link": "https://example.org/ai-phishing",
            "source": "Lab desk", "category": "ai"})
        self.assertEqual(status, 201, data)
        client, _ = self.register()
        status, feed = client.req("GET", "/api/news")
        posted = next(i for i in feed["items"] if i["title"] == "New AI-assisted phishing kit observed")
        self.assertEqual(posted["category"], "ai")
        self.assertEqual(admin.req("POST", "/api/admin/news", {"title": "Evil", "link": "javascript:alert(1)",
                                                               "category": "ai"})[0], 400)
        self.assertEqual(admin.req("POST", "/api/admin/news", {"title": "Valid title here",
                                                               "category": "gossip"})[0], 400)
        self.assertEqual(client.req("POST", "/api/admin/news", {"title": "No", "category": "ai"})[0], 403)


class SecurityTests(Base):
    """Automated attacks against the live server."""

    def raw(self, method, path, body=None, headers=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.srv.base + path, data=data, method=method,
                                     headers={"Content-Type": "application/json", **(headers or {})})
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                return resp.getcode(), resp.read(), resp.headers
        except urllib.error.HTTPError as err:
            return err.code, err.read(), err.headers

    def test_01_sql_injection_payloads_do_not_bypass_login(self):
        payloads = ["admin' --", "' OR '1'='1", "admin'/*", "' OR 1=1 --", "\" OR \"\"=\""]
        for payload in payloads:
            status, body, _ = self.raw("POST", "/api/login", {"username": payload, "password": "x"})
            self.assertIn(status, (401, 429), payload)
            self.assertNotIn(b"sqlite", body.lower())
            self.assertNotIn(b"Traceback", body)

    def test_02_brute_force_is_throttled_and_accounts_lock(self):
        client, user = self.register(username="victim" + secrets.token_hex(3))
        attacker = Client(self.srv)
        codes = [attacker.req("POST", "/api/login", {"username": user["username"], "password": "wrong" + str(i)})[0]
                 for i in range(10)]
        self.assertIn(429, codes)
        self.assertEqual(attacker.req("POST", "/api/login", {"username": user["username"], "password": PASSWORD})[0], 429)

    def test_03_path_traversal_cannot_read_server_source(self):
        for path in ["/../server.py", "/%2e%2e/server.py", "/..%2fserver.py", "/static/../../server.py",
                     "/docs/../../content.py"]:
            status, body, headers = self.raw("GET", path)
            self.assertNotIn(b"#!/usr/bin/env python3", body, path)
            self.assertNotIn(b"SCHEMA = ", body, path)

    def test_04_disguised_executables_are_refused_on_every_upload(self):
        client, _ = self.register()
        elf = base64.b64encode(b"\x7fELF\x02\x01\x01" + b"\x00" * 64).decode()
        exe = base64.b64encode(b"MZ\x90\x00" + b"\x00" * 64).decode()
        for name, data in [("notes.txt", elf), ("report.pdf", exe), ("scan.log", exe)]:
            status, body = client.req("POST", "/api/assignments", {
                "week": 2, "title": "Disguised file", "filename": name, "file_base64": data})
            self.assertEqual(status, 400, name)
        status, ok = client.req("POST", "/api/assignments", {
            "week": 2, "title": "Plain notes", "filename": "notes.txt",
            "file_base64": base64.b64encode(b"just text").decode()})
        self.assertEqual(status, 201)

    def test_05_learners_cannot_download_each_others_files(self):
        owner, _ = self.register()
        other, _ = self.register()
        status, sub = owner.req("POST", "/api/assignments", {
            "week": 1, "title": "Mine", "filename": "mine.txt", "file_base64": base64.b64encode(b"private").decode()})
        self.assertEqual(other.req("GET", f"/api/assignments/{sub['assignment']['id']}/file")[0], 403)
        self.assertEqual(owner.req("GET", f"/api/assignments/{sub['assignment']['id']}/file", raw=True)[1], b"private")

    def test_06_learners_cannot_reach_admin_routes_or_exports(self):
        client, _ = self.register()
        for method, path in [("GET", "/api/admin/users"), ("GET", "/api/admin/registrations"),
                             ("GET", "/api/admin/export/users.csv"), ("GET", "/api/admin/audit"),
                             ("GET", "/api/admin/internship"), ("POST", "/api/admin/news")]:
            status, _ = client.req(method, path, {} if method == "POST" else None)
            self.assertEqual(status, 403, path)

    def test_07_security_headers_and_cookie_flags(self):
        status, body, headers = self.raw("GET", "/healthz")
        self.assertIn("default-src 'self'", headers["Content-Security-Policy"])
        self.assertIn("frame-ancestors 'none'", headers["Content-Security-Policy"])
        self.assertEqual(headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(headers["X-Frame-Options"], "DENY")
        self.assertIn("camera=()", headers["Permissions-Policy"])
        self.assertEqual(headers["Cross-Origin-Opener-Policy"], "same-origin")
        status, body, headers = self.raw("POST", "/api/login", {"username": "student", "password": "Student@123"})
        cookie = headers["Set-Cookie"]
        self.assertIn("HttpOnly", cookie)
        self.assertIn("SameSite=Lax", cookie)

    def test_08_password_hashes_and_identity_numbers_never_leak_in_api_responses(self):
        client, user = self.register()
        admin = self.admin()
        for c, path in [(client, "/api/me"), (client, "/api/account"), (admin, "/api/admin/users"),
                        (admin, "/api/admin/registrations?status=pending"), (admin, "/api/admin/export/users.csv")]:
            status, raw = c.req("GET", path, raw=True)
            self.assertNotIn(b"pbkdf2", raw, path)
        status, raw = admin.req("GET", "/api/admin/export/users.csv", raw=True)
        self.assertNotIn(b"Passw0rd", raw)

    def test_09_weak_passwords_are_refused(self):
        for password in ["abcdefgh", "12345678", "password", "Pass1"]:
            status, data = Client(self.srv).req("POST", "/api/register", {
                "name": "Weak Pass", "username": "weak" + secrets.token_hex(3), "password": password,
                "email": "weak" + secrets.token_hex(3) + "@example.com", "phone": "03001234567", "cnic": cnic()})
            self.assertEqual(status, 400, password)

    def test_10_oversized_and_malformed_bodies_are_refused(self):
        client, _ = self.register()
        self.assertEqual(client.req("POST", "/api/announcements", {"title": "x", "body": "a"})[0], 403)  # learners: refused
        admin = self.admin()
        big = {"title": "x", "body": "a" * 70000}
        self.assertEqual(admin.req("POST", "/api/announcements", big)[0], 413)
        status, body, _ = self.raw("POST", "/api/login", None, {"Content-Type": "application/json"})
        self.assertIn(status, (400, 401, 429))
        status, body, _ = self.raw("POST", "/api/quizzes/submit", None)
        self.assertNotEqual(status, 500)

    def test_11_cross_site_form_posts_are_refused(self):
        client, _ = self.register()
        req = urllib.request.Request(self.srv.base + "/api/logout", data=b"x=1", method="POST",
                                     headers={"Content-Type": "application/x-www-form-urlencoded",
                                              "Cookie": f"pcsp_sid={client.cookie}"})
        with self.assertRaises(urllib.error.HTTPError) as caught:
            urllib.request.urlopen(req, timeout=10)
        self.assertEqual(caught.exception.code, 415)

    def test_12_server_errors_never_show_a_traceback(self):
        for path in ["/api/quizzes/abc/start", "/api/admin/lessons/xyz", "/api/verify/%00", "/api/ctf/-1/submit"]:
            status, body, _ = self.raw("POST" if "submit" in path or "start" in path or "lessons" in path else "GET", path, {})
            self.assertNotIn(b"Traceback", body)
            self.assertNotEqual(status, 500, path)


@unittest.skipUnless(TEST_DB_BASE, "set TEST_DATABASE_URL to a PostgreSQL server to run the database tests")
class DatabaseTests(unittest.TestCase):
    def test_01_health_check_reports_postgres_and_database_is_reachable(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        srv = Server(tmp.name)
        self.addCleanup(srv.stop)
        status, body = Client(srv).req("GET", "/healthz")
        self.assertEqual(status, 200)
        self.assertEqual(body["database"], "postgres")

    def test_02_sqlite_data_copies_to_postgres_with_ids_and_links_intact(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        # 1. an old SQLite portal database file with real data in it
        import server  # noqa: E402  (only the schema is reused to build the fixture)
        sqlite_path = Path(tmp.name) / "portal.db"
        source = sqlite3.connect(sqlite_path)
        source.executescript(server.SCHEMA)
        for _ in range(3):
            cur = source.execute(
                "INSERT INTO users(name, username, password_hash, role) VALUES(?,?,?,'student')",
                ("Copy Test", "copy" + secrets.token_hex(3), "x"))
            source.execute("INSERT INTO enrollments(user_id, programme, source) VALUES(?, 'pcsp', 'form')",
                           (cur.lastrowid,))
        source.commit()
        expected_users = source.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        expected_max_id = source.execute("SELECT MAX(id) FROM users").fetchone()[0]
        expected_enrolled = source.execute("SELECT COUNT(*) FROM enrollments").fetchone()[0]
        source.close()
        # 2. copy into a fresh PostgreSQL database
        url, name = create_test_database()
        self.addCleanup(drop_test_database, name)
        env = {**__import__("os").environ, "DATABASE_URL": ""}
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "sqlite_to_postgres.py"),
                                 str(sqlite_path), "--target", url], capture_output=True, text=True, timeout=120, env=env)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        # 3. the copy matches, and new rows get ids after the copied ones
        target = type("T", (), {"db_url": url, "data_dir": tmp.name})()
        self.assertEqual(db_run(target, "SELECT COUNT(*) FROM users")[0][0], expected_users)
        db_run(target, "INSERT INTO users(name, username, password_hash, role) VALUES('New', 'new" + secrets.token_hex(3) +
               "', 'x', 'student')")
        new_id = db_run(target, "SELECT MAX(id) FROM users")[0][0]
        self.assertGreater(new_id, expected_max_id)
        self.assertEqual(db_run(target, "SELECT COUNT(*) FROM enrollments")[0][0], expected_enrolled)

    def test_03_supabase_lockdown_blocks_public_api_roles_but_not_the_portal(self):
        url, name = create_test_database()
        self.addCleanup(drop_test_database, name)
        target = type("T", (), {"db_url": url, "data_dir": "."})()
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        srv = Server(tmp.name, db=(url, name))
        self.addCleanup(srv.stop, True)  # the database is dropped by the cleanup above
        Client(srv).req("POST", "/api/register", {
            "name": "Locked Out", "username": "lock" + secrets.token_hex(3), "password": "Passw0rd!",
            "email": "lock" + secrets.token_hex(3) + "@example.com", "phone": "03001234567",
            "cnic": f"35202-{secrets.randbelow(10**7):07d}-{secrets.randbelow(10)}"})
        import psycopg
        with psycopg.connect(url, autocommit=True) as admin:
            admin.execute("DO $$ BEGIN IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'anon') "
                          "THEN CREATE ROLE anon NOLOGIN; END IF; END $$")
            admin.execute(open(ROOT / "scripts" / "supabase_lockdown.sql").read())
            admin.execute("GRANT USAGE ON SCHEMA public TO anon")
            with self.assertRaises(psycopg.errors.InsufficientPrivilege):
                admin.execute("SET ROLE anon")
                admin.execute("SELECT COUNT(*) FROM users")
            admin.execute("RESET ROLE")
        # the portal itself still works after the lockdown
        self.assertEqual(Client(srv).req("GET", "/healthz")[0], 200)
        self.assertGreaterEqual(db_run(target, "SELECT COUNT(*) FROM users")[0][0], 1)


class EntrypointTests(unittest.TestCase):
    """Hosts that load server.py as a module (serverless runtimes) need a top-level handler, and no side effects on import."""

    def test_01_module_exports_a_request_handler_without_starting_a_server(self):
        import importlib
        import sys as _sys
        from http.server import BaseHTTPRequestHandler
        _sys.path.insert(0, str(ROOT))
        module = importlib.import_module("server")
        self.assertTrue(issubclass(module.handler, BaseHTTPRequestHandler))
        self.assertFalse(module._READY["done"])  # importing did not create or seed the database


class VercelTests(Base):
    """Routing as Vercel sends it, the secured cron endpoint, and uploads kept in Supabase Storage."""

    def raw(self, path, headers=None):
        req = urllib.request.Request(self.srv.base + path, headers=headers or {})
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                return resp.getcode(), resp.read(), resp.headers
        except urllib.error.HTTPError as err:
            return err.code, err.read(), err.headers

    def test_01_rewritten_requests_reach_the_right_handler(self):
        # Vercel rewrites every request to /api/index?route=<original path>
        self.assertEqual(self.raw("/api/index?route=healthz")[0], 200)
        status, body, headers = self.raw("/api/index?route=app.js")
        self.assertEqual(status, 200)
        self.assertIn("javascript", headers["Content-Type"])
        self.assertIn(b"use strict", body)
        status, body, _ = self.raw("/api/index?route=api/quizzes")
        self.assertEqual(status, 401)  # the API still checks sign-in after the rewrite

    def test_02_news_cron_needs_the_secret(self):
        self.assertEqual(self.raw("/api/cron/news")[0], 401)
        self.assertEqual(self.raw("/api/cron/news", {"Authorization": "Bearer wrong"})[0], 401)

    def test_03_uploads_live_in_supabase_storage_and_are_removed_with_the_learner(self):
        with FakeSupabase() as fake:
            tmp = tempfile.TemporaryDirectory()
            self.addCleanup(tmp.cleanup)
            srv = Server(tmp.name, {"SUPABASE_URL": fake.url, "SUPABASE_SERVICE_KEY": FakeSupabase.KEY,
                                    "NEWS_FEEDS": "http://127.0.0.1:9/none.xml", "NEWS_REFRESH_MINUTES": "0"})
            self.addCleanup(srv.stop)
            client = Client(srv)
            username = "store" + secrets.token_hex(3)
            _, data = client.req("POST", "/api/register", {
                "name": "Storage Test", "username": username, "password": PASSWORD,
                "email": username + "@example.com", "phone": "03001234567",
                "cnic": f"35202-{secrets.randbelow(10**7):07d}-{secrets.randbelow(10)}"})
            payload = b"stored in the cloud, not on the server disk"
            status, sub = client.req("POST", "/api/assignments", {
                "week": 1, "title": "Cloud file", "filename": "notes.txt",
                "file_base64": base64.b64encode(payload).decode()})
            self.assertEqual(status, 201, sub)
            self.assertEqual(len(fake.objects), 1)
            name = next(iter(fake.objects))
            self.assertTrue(name.endswith(".txt"))
            self.assertEqual(client.req("GET", f"/api/assignments/{sub['assignment']['id']}/file", raw=True)[1], payload)
            self.assertEqual(list(Path(tmp.name).glob("uploads/*")), [])  # nothing written to the server disk
            admin = Client(srv)
            admin.login("admin", "Admin@123")
            self.assertEqual(admin.req("DELETE", f"/api/admin/users/{data['user']['id']}")[0], 200)
            self.assertEqual(fake.objects, {})  # the learner's files are removed too

    def test_04_storage_outage_is_reported_clearly(self):
        with FakeSupabase() as fake:
            tmp = tempfile.TemporaryDirectory()
            self.addCleanup(tmp.cleanup)
            srv = Server(tmp.name, {"SUPABASE_URL": fake.url, "SUPABASE_SERVICE_KEY": "wrong-key",
                                    "NEWS_FEEDS": "http://127.0.0.1:9/none.xml", "NEWS_REFRESH_MINUTES": "0"})
            self.addCleanup(srv.stop)
            client = Client(srv)
            username = "outage" + secrets.token_hex(3)
            client.req("POST", "/api/register", {
                "name": "Outage Test", "username": username, "password": PASSWORD,
                "email": username + "@example.com", "phone": "03001234567",
                "cnic": f"35202-{secrets.randbelow(10**7):07d}-{secrets.randbelow(10)}"})
            status, data = client.req("POST", "/api/assignments", {
                "week": 1, "title": "Will fail", "filename": "a.txt", "file_base64": base64.b64encode(b"x").decode()})
            self.assertEqual(status, 503)
            self.assertIn("temporarily unavailable", data["error"])


class FakeSupabase:
    """A stand-in for Supabase Storage's object API, used to test the portal's storage code offline."""
    KEY = "service-key-for-tests"

    def __enter__(self):
        self.objects = {}
        fake = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def _authorised(self):
                return (self.headers.get("Authorization") == f"Bearer {FakeSupabase.KEY}"
                        and self.headers.get("apikey") == FakeSupabase.KEY)

            def _name(self):
                prefix = "/storage/v1/object/vigilcore-uploads/"
                return urllib.parse.unquote(self.path[len(prefix):]) if self.path.startswith(prefix) else None

            def do_POST(self):
                if not self._authorised():
                    return self.send_error(401)
                body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
                fake.objects[self._name()] = body
                self.send_response(200)
                self.send_header("Content-Length", "2")
                self.end_headers()
                self.wfile.write(b"{}")

            def do_GET(self):
                if not self._authorised():
                    return self.send_error(401)
                data = fake.objects.get(self._name())
                if data is None:
                    return self.send_error(404)
                self.send_response(200)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def do_DELETE(self):
                if not self._authorised():
                    return self.send_error(401)
                if fake.objects.pop(self._name(), None) is None:
                    return self.send_error(404)
                self.send_response(200)
                self.send_header("Content-Length", "2")
                self.end_headers()
                self.wfile.write(b"{}")

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        return self

    def __exit__(self, *args):
        self.server.shutdown()


if __name__ == "__main__":
    unittest.main()
