#!/usr/bin/env python3
"""Professional Cyber Security Training Portal.

Standard library only (Python 3.9+). Run locally with:

    python3 server.py        then open http://localhost:8000
"""
import base64
import binascii
import csv
import io
import datetime as dt
import hashlib
import hmac
import json
import mimetypes
import os
import re
import secrets
import sys
import threading
import time
import traceback
import urllib.parse
import urllib.request
import uuid
import xml.etree.ElementTree as ET
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse

BASE = Path(__file__).resolve().parent


def load_dotenv():
    """Load KEY=VALUE lines from .env in the project folder. Real environment variables win."""
    path = BASE / ".env"
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        if line.startswith("export "):
            line = line[7:].strip()
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


load_dotenv()

import content  # noqa: E402
import content_ur  # noqa: E402
import db as dbmod  # noqa: E402
import quizgen  # noqa: E402
import storage as storagemod  # noqa: E402

STATIC_DIR = Path(os.environ.get("STATIC_DIR", BASE / "static")).resolve()
DATA_DIR = Path(os.environ.get("DATA_DIR", BASE / "data")).resolve()
UPLOAD_DIR = DATA_DIR / "uploads"

PRODUCTION = os.environ.get("PRODUCTION") == "1"
COOKIE_SECURE = os.environ.get("COOKIE_SECURE") == "1"
CREATE_DEMO_STUDENT = os.environ.get("CREATE_DEMO_STUDENT", "0" if PRODUCTION else "1") == "1"
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "")

SESSION_COOKIE = "pcsp_sid"
SESSION_SECONDS = 7 * 24 * 3600
PBKDF2_ROUNDS = 200_000
MAX_JSON = 64 * 1024
MAX_UPLOAD = int(float(os.environ.get("MAX_UPLOAD_MB", "8")) * 1024 * 1024)
MAX_UPLOAD_BODY = MAX_UPLOAD * 4 // 3 + 256 * 1024  # base64 adds about a third
ALLOWED_EXT = {
    ".pdf", ".png", ".jpg", ".jpeg", ".gif", ".zip", ".docx", ".xlsx", ".pptx",
    ".doc", ".xls", ".ppt", ".txt", ".md", ".log", ".pcap", ".pcapng", ".py", ".sh",
}
ATTENDANCE_STATUSES = ("present", "late", "absent")
ATTENDANCE_REQUIRED = 80
TOTAL_WEEKS = 26
TOTAL_MODULES = 6
TS_FORMAT = "%Y-%m-%d %H:%M:%S"
CSP = ("default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; "
       "frame-src https://www.youtube-nocookie.com; base-uri 'none'; frame-ancestors 'none'; "
       "form-action 'self'")

USERNAME_RE = re.compile(r"^[a-z0-9_.-]{3,32}$")
TIME_RE = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")
PROGRESS_KEY_RE = re.compile(r"^(w([1-9]|1\d|2[0-6])|m[1-6]|c[0-5])$")
COURSE_KEY_RE = re.compile(r"^k\d{1,4}$")

SCHEMA = """
CREATE TABLE IF NOT EXISTS users(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  username TEXT NOT NULL UNIQUE,
  password_hash TEXT NOT NULL,
  role TEXT NOT NULL CHECK(role IN ('student','admin')),
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS sessions(
  token TEXT PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  expires_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS modules(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  slug TEXT NOT NULL UNIQUE,
  title TEXT NOT NULL,
  phase INTEGER NOT NULL,
  week_start INTEGER NOT NULL,
  week_end INTEGER NOT NULL,
  outcomes TEXT NOT NULL,
  tools TEXT NOT NULL,
  extended_content TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS lessons(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  module_id INTEGER NOT NULL REFERENCES modules(id) ON DELETE CASCADE,
  week INTEGER NOT NULL UNIQUE CHECK(week BETWEEN 1 AND 26),
  title TEXT NOT NULL,
  topics TEXT NOT NULL,
  lab_task TEXT NOT NULL,
  evidence TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS quizzes(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  module_id INTEGER NOT NULL UNIQUE REFERENCES modules(id) ON DELETE CASCADE,
  title TEXT NOT NULL,
  pass_mark INTEGER NOT NULL DEFAULT 60
);
CREATE TABLE IF NOT EXISTS quiz_questions(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  quiz_id INTEGER NOT NULL REFERENCES quizzes(id) ON DELETE CASCADE,
  question TEXT NOT NULL,
  options_json TEXT NOT NULL,
  correct_index INTEGER NOT NULL,
  explanation TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS progress(
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  item_key TEXT NOT NULL,
  completed INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY(user_id, item_key)
);
CREATE TABLE IF NOT EXISTS quiz_results(
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  quiz_id INTEGER NOT NULL REFERENCES quizzes(id) ON DELETE CASCADE,
  best_score INTEGER NOT NULL DEFAULT 0,
  total INTEGER NOT NULL,
  attempts INTEGER NOT NULL DEFAULT 0,
  updated_at TEXT NOT NULL DEFAULT (datetime('now')),
  PRIMARY KEY(user_id, quiz_id)
);
CREATE TABLE IF NOT EXISTS assignments(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  week INTEGER NOT NULL CHECK(week BETWEEN 1 AND 26),
  title TEXT NOT NULL,
  body TEXT NOT NULL DEFAULT '',
  filename TEXT,
  stored_path TEXT,
  status TEXT NOT NULL DEFAULT 'submitted' CHECK(status IN ('submitted','passed','needs_work')),
  grade INTEGER,
  feedback TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS announcements(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  body TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS class_sessions(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  week INTEGER NOT NULL CHECK(week BETWEEN 1 AND 26),
  title TEXT NOT NULL,
  date TEXT NOT NULL,
  start_time TEXT NOT NULL,
  end_time TEXT NOT NULL,
  location TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS attendance(
  session_id INTEGER NOT NULL REFERENCES class_sessions(id) ON DELETE CASCADE,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  status TEXT NOT NULL CHECK(status IN ('present','late','absent')),
  PRIMARY KEY(session_id, user_id)
);
CREATE TABLE IF NOT EXISTS certificates(
  user_id INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  code TEXT NOT NULL UNIQUE,
  issued_at TEXT NOT NULL DEFAULT (datetime('now')),
  issued_by INTEGER REFERENCES users(id) ON DELETE SET NULL
);
CREATE TABLE IF NOT EXISTS events(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  kind TEXT NOT NULL CHECK(kind IN ('hackathon','ctf')),
  title TEXT NOT NULL,
  organiser TEXT NOT NULL DEFAULT '',
  starts_on TEXT,
  ends_on TEXT,
  location TEXT NOT NULL DEFAULT '',
  url TEXT,
  note TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS ctf_challenges(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  slug TEXT NOT NULL UNIQUE,
  title TEXT NOT NULL,
  category TEXT NOT NULL,
  difficulty TEXT NOT NULL,
  points INTEGER NOT NULL,
  scenario TEXT NOT NULL,
  artifact TEXT NOT NULL,
  hint TEXT NOT NULL,
  flag_sha256 TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS ctf_solves(
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  challenge_id INTEGER NOT NULL REFERENCES ctf_challenges(id) ON DELETE CASCADE,
  solved_at TEXT NOT NULL DEFAULT (datetime('now')),
  PRIMARY KEY(user_id, challenge_id)
);
CREATE TABLE IF NOT EXISTS track_certificates(
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  track TEXT NOT NULL,
  code TEXT NOT NULL UNIQUE,
  issued_at TEXT NOT NULL DEFAULT (datetime('now')),
  PRIMARY KEY(user_id, track)
);
CREATE TABLE IF NOT EXISTS enrollments(
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  programme TEXT NOT NULL DEFAULT 'pcsp',
  source TEXT NOT NULL DEFAULT 'form',
  enrolled_at TEXT NOT NULL DEFAULT (datetime('now')),
  PRIMARY KEY(user_id, programme)
);
CREATE TABLE IF NOT EXISTS oauth_accounts(
  provider TEXT NOT NULL,
  provider_id TEXT NOT NULL,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  email TEXT,
  linked_at TEXT NOT NULL DEFAULT (datetime('now')),
  PRIMARY KEY(provider, provider_id)
);
CREATE TABLE IF NOT EXISTS quiz_sessions(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  quiz_id INTEGER NOT NULL REFERENCES quizzes(id) ON DELETE CASCADE,
  questions_json TEXT NOT NULL,
  submitted INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS badges_issued(
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  badge_id TEXT NOT NULL,
  token TEXT NOT NULL UNIQUE,
  earned_at TEXT NOT NULL DEFAULT (datetime('now')),
  PRIMARY KEY(user_id, badge_id)
);
CREATE TABLE IF NOT EXISTS audit_log(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  at TEXT NOT NULL DEFAULT (datetime('now')),
  actor_id INTEGER,
  action TEXT NOT NULL,
  target TEXT NOT NULL DEFAULT '',
  detail TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS internship_settings(
  id INTEGER PRIMARY KEY CHECK(id = 1),
  title TEXT NOT NULL,
  duration_months INTEGER NOT NULL,
  guidelines TEXT NOT NULL,
  trainer_name TEXT NOT NULL,
  trainer_phone TEXT NOT NULL,
  trainer_email TEXT NOT NULL,
  updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS internship_tasks(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  month INTEGER NOT NULL CHECK(month BETWEEN 1 AND 12),
  title TEXT NOT NULL,
  description TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS internship_applications(
  user_id INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  status TEXT NOT NULL CHECK(status IN ('pending','approved','rejected','completed')),
  applied_at TEXT NOT NULL DEFAULT (datetime('now')),
  decided_at TEXT
);
CREATE TABLE IF NOT EXISTS internship_submissions(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  task_id INTEGER NOT NULL REFERENCES internship_tasks(id) ON DELETE CASCADE,
  body TEXT NOT NULL DEFAULT '',
  filename TEXT,
  stored_path TEXT,
  status TEXT NOT NULL DEFAULT 'submitted' CHECK(status IN ('submitted','approved','needs_work')),
  feedback TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS seed_marks(
  key TEXT PRIMARY KEY
);
CREATE TABLE IF NOT EXISTS news_items(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  source TEXT NOT NULL,
  title TEXT NOT NULL,
  link TEXT NOT NULL UNIQUE,
  published TEXT NOT NULL DEFAULT '',
  fetched_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS resources(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  kind TEXT NOT NULL CHECK(kind IN ('video','material','link')),
  title TEXT NOT NULL,
  url TEXT,
  body TEXT NOT NULL DEFAULT '',
  week INTEGER CHECK(week IS NULL OR week BETWEEN 1 AND 26),
  module_slug TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS courses(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  track TEXT NOT NULL,
  level TEXT NOT NULL CHECK(level IN ('beginner','intermediate','advanced')),
  title TEXT NOT NULL,
  summary TEXT NOT NULL,
  topics TEXT NOT NULL,
  hands_on TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS projects(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  week INTEGER NOT NULL CHECK(week BETWEEN 1 AND 26),
  title TEXT NOT NULL,
  brief TEXT NOT NULL,
  deliverables TEXT NOT NULL,
  skills TEXT NOT NULL
);
"""


# ---------------------------------------------------------------- utilities

def now_utc():
    return dt.datetime.now(dt.timezone.utc)


def iso_now():
    return now_utc().strftime(TS_FORMAT)


def connect():
    """Open the PostgreSQL connection (DATABASE_URL is required)."""
    return dbmod.connect()


def hash_password(password):
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PBKDF2_ROUNDS)
    return f"pbkdf2_sha256${PBKDF2_ROUNDS}${salt.hex()}${digest.hex()}"


def verify_password(password, stored):
    try:
        _, rounds, salt_hex, digest_hex = stored.split("$")
        digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"),
                                     bytes.fromhex(salt_hex), int(rounds))
    except (ValueError, TypeError):
        return False
    return hmac.compare_digest(digest.hex(), digest_hex)


def cookie_header(value, max_age):
    parts = [f"{SESSION_COOKIE}={value}", "Path=/", "HttpOnly", "SameSite=Lax", f"Max-Age={max_age}"]
    if COOKIE_SECURE:
        parts.append("Secure")
    return "; ".join(parts)


EXECUTABLE_MAGIC = (b"MZ", b"\x7fELF", b"\xfe\xed\xfa\xce", b"\xce\xfa\xed\xfe",
                    b"\xfe\xed\xfa\xcf", b"\xcf\xfa\xed\xfe", b"\xca\xfe\xba\xbe")


def reject_executable(data):
    """Refuse Windows, Linux, macOS binaries even when they are renamed to an allowed extension."""
    if any(data.startswith(magic) for magic in EXECUTABLE_MAGIC):
        raise ApiError(400, "Executable files are not accepted")


def storage_for():
    return storagemod.make_storage(UPLOAD_DIR)


def store_upload(filename, file_b64):
    original = safe_filename(filename)
    ext = os.path.splitext(original)[1].lower()
    if ext not in ALLOWED_EXT:
        raise ApiError(400, f"File type '{ext or 'none'}' is not allowed")
    try:
        data = base64.b64decode(file_b64, validate=True)
    except (binascii.Error, ValueError):
        raise ApiError(400, "File data is not valid base64")
    if not data:
        raise ApiError(400, "The file is empty")
    if len(data) > MAX_UPLOAD:
        raise ApiError(413, "The file is larger than 8 MB")
    reject_executable(data)
    stored = f"{uuid.uuid4().hex}{ext}"
    storage_for().put(stored, data)
    return original, stored


def safe_filename(name):
    base = os.path.basename(name.replace("\\", "/"))
    cleaned = re.sub(r"[^A-Za-z0-9._ -]", "_", base).strip()
    return cleaned[:120] or "upload"


class ApiError(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status
        self.message = message


class Raw:
    def __init__(self, data, filename=None, content_type="application/octet-stream"):
        self.data = data
        self.filename = filename
        self.content_type = content_type


def clean_text(value, label, min_len=1, max_len=200, required=True):
    if value is None or value == "":
        if required:
            raise ApiError(400, f"{label} is required")
        return ""
    if not isinstance(value, str):
        raise ApiError(400, f"{label} must be text")
    value = value.strip()
    if len(value) < min_len:
        raise ApiError(400, f"{label} must be at least {min_len} characters")
    if len(value) > max_len:
        raise ApiError(400, f"{label} must be at most {max_len} characters")
    return value


def clean_int(value, label, lo, hi):
    if isinstance(value, str) and value.strip().isdigit():
        value = int(value.strip())
    if isinstance(value, bool) or not isinstance(value, int):
        raise ApiError(400, f"{label} must be a whole number")
    if not lo <= value <= hi:
        raise ApiError(400, f"{label} must be between {lo} and {hi}")
    return value


COMMON_PASSWORDS = {"password", "password1", "12345678", "123456789", "qwerty123", "letmein1", "welcome1",
                    "iloveyou", "admin123", "abc12345", "11111111", "passw0rd"}


def clean_password(value):
    if not isinstance(value, str) or not 8 <= len(value) <= 200:
        raise ApiError(400, "Password must be 8 to 200 characters")
    if not re.search(r"[A-Za-z]", value) or not re.search(r"\d", value):
        raise ApiError(400, "Password must include at least one letter and one digit")
    if value.lower() in COMMON_PASSWORDS:
        raise ApiError(400, "That password is too common. Choose another")
    return value


def clean_phone(value):
    s = re.sub(r"[\s\-()]", "", str(value or ""))
    if not re.fullmatch(r"\+?\d{10,15}", s):
        raise ApiError(400, "Enter a valid phone number (10 to 15 digits, optional +)")
    return s


def clean_cnic(value):
    """Pakistani CNIC: 13 digits, written 12345-1234567-1."""
    raw = str(value or "")
    digits = re.sub(r"\D", "", raw)
    if len(digits) != 13 or re.sub(r"[\s\-]", "", raw) != digits:
        raise ApiError(400, "Enter a valid ID card (CNIC) number: 13 digits, for example 35202-1234567-1")
    return f"{digits[:5]}-{digits[5:12]}-{digits[12]}"


def mask_phone(p):
    return ("*" * max(len(p) - 4, 0)) + p[-4:] if p else ""


def mask_cnic(c):
    return f"*****-******{c[-2:]}" if c else ""


RATE = {}
RATE_LOCK = threading.Lock()


def rate_blocked(key, limit, window):
    now = time.time()
    with RATE_LOCK:
        hits = [t for t in RATE.get(key, []) if now - t < window]
        RATE[key] = hits
        return len(hits) >= limit


def rate_record(key):
    with RATE_LOCK:
        RATE.setdefault(key, []).append(time.time())


def client_ip(handler):
    """Address used for rate limits. Behind Caddy, TRUST_PROXY=1 reads the X-Forwarded-For set by the proxy."""
    if os.environ.get("TRUST_PROXY") == "1":
        forwarded = (handler.headers.get("X-Forwarded-For") or "").split(",")[0].strip()
        if forwarded:
            return forwarded
    return handler.client_address[0]


def audit(db, actor_id, action, target="", detail=""):
    db.execute("INSERT INTO audit_log(actor_id, action, target, detail) VALUES(?,?,?,?)",
               (actor_id, action, str(target)[:200], str(detail)[:500]))


def require_approved(c):
    """Learners must be approved by an admin before they can take part in the course."""
    if c.user["role"] == "admin":
        return
    if c.user["approval_status"] != "approved":
        raise ApiError(403, "Your registration is awaiting admin approval")


def clean_username(value):
    username = clean_text(value, "Username", 3, 32).lower()
    if not USERNAME_RE.match(username):
        raise ApiError(400, "Username must be 3-32 characters: letters, digits, dot, dash or underscore")
    return username


def clean_date(value, label="Date"):
    try:
        return dt.date.fromisoformat(str(value)).isoformat()
    except ValueError:
        raise ApiError(400, f"{label} must be YYYY-MM-DD")


def clean_time(value, label):
    if not isinstance(value, str) or not TIME_RE.match(value):
        raise ApiError(400, f"{label} must be HH:MM (24-hour)")
    return value


def with_ur(item, table, key):
    """Add Urdu fields (suffix _ur) from content_ur for the given key."""
    for field, value in table.get(key, {}).items():
        item[field + "_ur"] = value
    return item


EMAIL_RE = re.compile(r"^[^@\s]{1,64}@[^@\s]{1,190}\.[A-Za-z]{2,24}$")


def clean_email(value):
    if value in (None, ""):
        return None
    if not isinstance(value, str) or len(value) > 254 or not EMAIL_RE.match(value.strip()):
        raise ApiError(400, "Enter a valid email address")
    return value.strip().lower()


def enroll(db, uid, source):
    db.execute("INSERT OR IGNORE INTO enrollments(user_id, programme, source) VALUES(?, 'pcsp', ?)", (uid, source))


def user_public(row):
    keys = row.keys()
    return {"id": row["id"], "name": row["name"], "username": row["username"], "role": row["role"],
            "approval_status": row["approval_status"] if "approval_status" in keys else "approved",
            "email": row["email"] if "email" in keys else None}


def int_param(ctx, name):
    raw = str(ctx.params.get(name, ""))
    if not raw.isdigit():
        raise ApiError(404, "Not found")
    return int(raw)


def find_user_by_token(db, token):
    return db.execute(
        "SELECT u.* FROM sessions s JOIN users u ON u.id = s.user_id "
        "WHERE s.token = ? AND s.expires_at > ?", (token, iso_now())).fetchone()


# ------------------------------------------------------------- derived data

def progress_summary(db, uid):
    rows = db.execute("SELECT item_key, completed FROM progress WHERE user_id = ?", (uid,)).fetchall()
    items = {r["item_key"]: bool(r["completed"]) for r in rows}
    lessons = sum(1 for k, v in items.items() if v and k.startswith("w"))
    modules = sum(1 for k, v in items.items() if v and k.startswith("m"))
    milestones = sum(1 for k, v in items.items() if v and k.startswith("c"))
    courses_done = sum(1 for k, v in items.items() if v and k.startswith("k"))
    percent = round((lessons + modules) / (TOTAL_WEEKS + TOTAL_MODULES) * 100)
    return {"items": items, "lessons_done": lessons, "modules_done": modules,
            "certs_done": milestones, "courses_done": courses_done, "percent": percent}


def attendance_summary(db, uid):
    today = dt.date.today().isoformat()
    held = db.execute(
        "SELECT COUNT(*) FROM class_sessions s WHERE s.date <= ? OR EXISTS "
        "(SELECT 1 FROM attendance a WHERE a.session_id = s.id AND a.user_id = ?)",
        (today, uid)).fetchone()[0]
    attended = db.execute(
        "SELECT COUNT(*) FROM attendance WHERE user_id = ? AND status IN ('present','late')",
        (uid,)).fetchone()[0]
    percent = round(attended / held * 100, 1) if held else 0.0
    return {"held": held, "attended": attended, "percent": percent,
            "required": ATTENDANCE_REQUIRED,
            "below_required": bool(held) and percent < ATTENDANCE_REQUIRED}


def quiz_stats(db, uid):
    quiz_ids = [r["id"] for r in db.execute("SELECT id FROM quizzes ORDER BY id")]
    results = {r["quiz_id"]: r for r in db.execute(
        "SELECT quiz_id, best_score, total, attempts FROM quiz_results WHERE user_id = ?", (uid,))}
    attempted = sum(1 for q in quiz_ids if q in results and results[q]["attempts"] > 0)
    percents = [round(results[q]["best_score"] / results[q]["total"] * 100) if q in results else 0
                for q in quiz_ids]
    average = round(sum(percents) / len(percents)) if percents else 0
    return {"attempted": attempted, "total": len(quiz_ids), "average": average}


def certificate_status(db, uid):
    total_lessons = db.execute("SELECT COUNT(*) FROM lessons").fetchone()[0]
    total_modules = db.execute("SELECT COUNT(*) FROM modules").fetchone()[0]
    prog = progress_summary(db, uid)
    quiz = quiz_stats(db, uid)
    checklist = [
        {"label": f"{prog['lessons_done']}/{total_lessons} weekly lessons completed",
         "done": prog["lessons_done"] >= total_lessons},
        {"label": f"{prog['modules_done']}/{total_modules} modules completed",
         "done": prog["modules_done"] >= total_modules},
        {"label": f"{quiz['attempted']}/{quiz['total']} module quizzes attempted",
         "done": quiz["attempted"] >= quiz["total"]},
        {"label": f"Quiz average {quiz['average']}% (60% needed)", "done": quiz["average"] >= 60},
    ]
    return {"eligible": all(x["done"] for x in checklist), "checklist": checklist,
            "average": quiz["average"]}


def fetch_certificate(db, uid):
    row = db.execute(
        "SELECT c.code, c.issued_at, u.name FROM certificates c JOIN users u ON u.id = c.user_id "
        "WHERE c.user_id = ?", (uid,)).fetchone()
    return dict(row) if row else None


def new_certificate_code(db):
    while True:
        code = "PCSP-" + secrets.token_hex(4).upper()
        if not db.execute("SELECT 1 FROM certificates WHERE code = ? UNION SELECT 1 FROM track_certificates "
                          "WHERE code = ?", (code, code)).fetchone():
            return code


def quiz_list(db, uid):
    out = []
    for q in db.execute("SELECT q.id, q.title, q.pass_mark, m.slug FROM quizzes q "
                        "JOIN modules m ON m.id = q.module_id ORDER BY m.week_start, q.id"):
        questions = db.execute("SELECT id, question, options_json FROM quiz_questions "
                               "WHERE quiz_id = ? ORDER BY id", (q["id"],)).fetchall()
        res = db.execute("SELECT best_score, total, attempts FROM quiz_results "
                         "WHERE user_id = ? AND quiz_id = ?", (uid, q["id"])).fetchone()
        result = None
        if res:
            pct = round(res["best_score"] / res["total"] * 100)
            result = {"best_score": res["best_score"], "total": res["total"],
                      "attempts": res["attempts"], "percent": pct,
                      "passed": pct >= q["pass_mark"]}
        out.append({
            "id": q["id"], "title": q["title"], "module_slug": q["slug"], "pass_mark": q["pass_mark"],
            "question_count": len(questions),
            "result": result,
        })
    return out


def assignment_out(row):
    data = dict(row)
    data.pop("stored_path", None)
    data["has_file"] = bool(row["filename"])
    return data


# ------------------------------------------------------------------ routing

class Ctx:
    def __init__(self, handler, db, user, token, query, params):
        self.handler = handler
        self.db = db
        self.user = user
        self.token = token
        self.query = query
        self.params = params
        self.cookies = []
        self._body = None

    def json(self, limit=MAX_JSON):
        if self._body is None:
            length = int(self.handler.headers.get("Content-Length") or 0)
            if length > limit:
                raise ApiError(413, "Request is too large")
            raw = self.handler.rfile.read(length) if length else b""
            if raw.strip() == b"":
                body = {}
            else:
                try:
                    body = json.loads(raw)
                except (ValueError, UnicodeDecodeError):
                    raise ApiError(400, "Request body must be valid JSON")
            if not isinstance(body, dict):
                raise ApiError(400, "Request body must be a JSON object")
            self._body = body
        return self._body

    def start_session(self, user_id):
        token = secrets.token_urlsafe(32)
        expires = (now_utc() + dt.timedelta(seconds=SESSION_SECONDS)).strftime(TS_FORMAT)
        self.db.execute("INSERT INTO sessions(token, user_id, expires_at) VALUES(?,?,?)",
                        (token, user_id, expires))
        self.cookies.append(cookie_header(token, SESSION_SECONDS))
        self.token = token


ROUTES = []


def route(method, pattern, auth="user"):
    compiled = re.compile("^" + re.sub(r":(\w+)", r"(?P<\1>[^/]+)", pattern) + "$")

    def wrap(fn):
        ROUTES.append((method, compiled, fn, auth))
        return fn
    return wrap


# --------------------------------------------------------------- auth routes

@route("GET", "/healthz", "public")
def healthz(c):
    c.db.execute("SELECT 1")  # confirms the database is reachable
    return 200, {"status": "ok", "database": dbmod.BACKEND}


@route("POST", "/api/register", "public")
def register(c):
    ip = client_ip(c.handler)
    if rate_blocked(f"reg:{ip}", 20, 3600):
        raise ApiError(429, "Too many sign-ups from this network. Try again later.")
    b = c.json()
    name = clean_text(b.get("name"), "Full name", 2, 80)
    username = clean_username(b.get("username"))
    password = clean_password(b.get("password"))
    email = clean_email(b.get("email"))
    if not email:
        raise ApiError(400, "Email is required")
    phone = clean_phone(b.get("phone"))
    cnic = clean_cnic(b.get("cnic"))
    if c.db.execute("SELECT 1 FROM users WHERE username = ?", (username,)).fetchone():
        raise ApiError(409, "That username is already taken")
    if c.db.execute("SELECT 1 FROM users WHERE lower(email) = ?", (email,)).fetchone():
        raise ApiError(409, "That email is already registered")
    if c.db.execute("SELECT 1 FROM users WHERE cnic = ?", (cnic,)).fetchone():
        raise ApiError(409, "That ID card number is already registered")
    cur = c.db.execute(
        "INSERT INTO users(name, full_name, username, password_hash, role, email, phone, cnic, approval_status) "
        "VALUES(?,?,?,?,'student',?,?,?,'pending')",
        (name, name, username, hash_password(password), email, phone, cnic))
    uid = cur.lastrowid
    enroll(c.db, uid, "form")
    rate_record(f"reg:{ip}")
    row = c.db.execute("SELECT * FROM users WHERE id = ?", (uid,)).fetchone()
    c.start_session(uid)
    return 201, {"user": user_public(row),
                 "message": "Thank you. Your details were received. An admin will approve your registration before the course opens."}


TOO_MANY = "Too many failed attempts. Please wait a few minutes and try again."


@route("POST", "/api/login", "public")
def login(c):
    ip = client_ip(c.handler)
    if rate_blocked(f"ip:{ip}", 30, 900):
        raise ApiError(429, TOO_MANY)
    b = c.json()
    username = str(b.get("username") or "").strip().lower()
    password = str(b.get("password") or "")
    row = c.db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    if row and row["locked_until"] and row["locked_until"] > iso_now():
        raise ApiError(429, TOO_MANY)
    if not row or not verify_password(password, row["password_hash"]):
        rate_record(f"ip:{ip}")
        if row:
            fails = row["failed_logins"] + 1
            locked = (now_utc() + dt.timedelta(minutes=15)).strftime(TS_FORMAT) if fails >= 8 else None
            c.db.execute("UPDATE users SET failed_logins = ?, locked_until = ? WHERE id = ?",
                         (fails, locked, row["id"]))
            c.db.commit()  # keep the failure count even though this request is refused
        raise ApiError(401, "Wrong username or password")
    c.db.execute("UPDATE users SET failed_logins = 0, locked_until = NULL, last_login = ? WHERE id = ?",
                 (iso_now(), row["id"]))
    c.db.execute("DELETE FROM sessions WHERE expires_at <= ?", (iso_now(),))
    c.start_session(row["id"])
    return 200, {"user": user_public(row)}


@route("POST", "/api/logout", "public")
def logout(c):
    if c.token:
        c.db.execute("DELETE FROM sessions WHERE token = ?", (c.token,))
    c.cookies.append(cookie_header("", 0))
    return 200, {"ok": True}


@route("GET", "/api/me", "user")
def me(c):
    return 200, {"user": user_public(c.user)}


@route("POST", "/api/enrolment-details", "user")
def enrolment_details(c):
    if c.user["approval_status"] == "approved" and c.user["role"] != "admin":
        raise ApiError(409, "Your details are locked after approval. Contact the admin to change them.")
    b = c.json()
    name = clean_text(b.get("full_name"), "Full name", 2, 80)
    email = clean_email(b.get("email")) or c.user["email"]
    if not email:
        raise ApiError(400, "Email is required")
    phone = clean_phone(b.get("phone"))
    cnic = clean_cnic(b.get("cnic"))
    if c.db.execute("SELECT id FROM users WHERE cnic = ? AND id <> ?", (cnic, c.user["id"])).fetchone():
        raise ApiError(409, "That ID card number is already registered")
    c.db.execute("UPDATE users SET name = ?, full_name = ?, email = ?, phone = ?, cnic = ? WHERE id = ?",
                 (name, name, email, phone, cnic, c.user["id"]))
    return 200, {"ok": True}


@route("GET", "/api/account", "user")
def get_account(c):
    row = c.db.execute("SELECT * FROM enrollments WHERE user_id = ? AND programme = 'pcsp'",
                       (c.user["id"],)).fetchone()
    linked = [r["provider"] for r in c.db.execute(
        "SELECT provider FROM oauth_accounts WHERE user_id = ? ORDER BY provider", (c.user["id"],))]
    return 200, {"user": {**user_public(c.user), "email": c.user["email"]},
                 "identity_complete": bool(c.user["cnic"] and c.user["phone"]),
                 "enrollment": dict(row) if row else None, "linked_accounts": linked}


@route("POST", "/api/enroll", "user")
def enroll_route(c):
    enroll(c.db, c.user["id"], "self")
    row = c.db.execute("SELECT * FROM enrollments WHERE user_id = ? AND programme = 'pcsp'",
                       (c.user["id"],)).fetchone()
    return 200, {"enrollment": dict(row)}


@route("POST", "/api/change-password", "user")
def change_password(c):
    b = c.json()
    if not verify_password(str(b.get("current_password") or ""), c.user["password_hash"]):
        raise ApiError(400, "Current password is incorrect")
    new = clean_password(b.get("new_password"))
    c.db.execute("UPDATE users SET password_hash = ? WHERE id = ?", (hash_password(new), c.user["id"]))
    c.db.execute("DELETE FROM sessions WHERE user_id = ? AND token <> ?", (c.user["id"], c.token or ""))
    return 200, {"ok": True}


# ------------------------------------------------------------ content & progress

@route("GET", "/api/content", "user")
def get_content(c):
    mods = c.db.execute("SELECT * FROM modules ORDER BY week_start, id").fetchall()
    keys = {m["id"]: f"m{i + 1}" for i, m in enumerate(mods)}
    modules = [with_ur({"key": keys[m["id"]], "slug": m["slug"], "title": m["title"], "phase": m["phase"],
                        "week_start": m["week_start"], "week_end": m["week_end"],
                        "outcomes": json.loads(m["outcomes"]), "tools": json.loads(m["tools"]),
                        "extended_content": m["extended_content"]}, content_ur.MODULES, m["slug"]) for m in mods]
    lessons = [with_ur({"week": r["week"], "key": f"w{r['week']}", "title": r["title"],
                        "topics": json.loads(r["topics"]), "lab_task": r["lab_task"], "evidence": r["evidence"],
                        "module_key": keys[r["module_id"]], "module_title": r["module_title"]},
                       content_ur.LESSONS, r["week"])
               for r in c.db.execute(
                   "SELECT l.*, m.title AS module_title FROM lessons l JOIN modules m ON m.id = l.module_id "
                   "ORDER BY l.week")]
    return 200, {"programme": content.PROGRAMME,
                 "phases": [with_ur(dict(p), content_ur.PHASES, p["weeks"]) for p in content.PHASES],
                 "gates": [with_ur(dict(g), content_ur.GATES, g["week"]) for g in content.GATES],
                 "modules": modules, "lessons": lessons, "certifications": content.CERTIFICATIONS,
                 "careers": [with_ur(dict(x), content_ur.CAREERS, x["title"]) for x in content.CAREERS],
                 "assessment": content.ASSESSMENT,
                 "grade_bands": content.GRADE_BANDS,
                 "internship": internship_settings(c.db),
                 "tracks": [with_ur(dict(t), content_ur.TRACKS, t["key"]) for t in content.TRACKS],
                 "courses": [with_ur({"key": f"k{r['id']}", "track": r["track"], "level": r["level"],
                                      "title": r["title"], "summary": r["summary"],
                                      "topics": json.loads(r["topics"]), "hands_on": r["hands_on"]},
                                     content_ur.COURSES, r["title"])
                             for r in c.db.execute("SELECT * FROM courses ORDER BY id")]}


@route("GET", "/api/progress", "user")
def get_progress(c):
    return 200, progress_summary(c.db, c.user["id"])


@route("PUT", "/api/progress", "user")
def put_progress(c):
    require_approved(c)
    b = c.json()
    key = str(b.get("item_key") or "")
    if COURSE_KEY_RE.match(key):
        if not c.db.execute("SELECT 1 FROM courses WHERE id = ?", (int(key[1:]),)).fetchone():
            raise ApiError(400, "Unknown course")
    elif not PROGRESS_KEY_RE.match(key):
        raise ApiError(400, "item_key must be w1-w26, m1-m6, c0-c5 or a course key")
    completed = b.get("completed")
    if not isinstance(completed, bool):
        raise ApiError(400, "completed must be true or false")
    c.db.execute(
        "INSERT INTO progress(user_id, item_key, completed) VALUES(?,?,?) "
        "ON CONFLICT(user_id, item_key) DO UPDATE SET completed = excluded.completed",
        (c.user["id"], key, int(completed)))
    sync_track_certificates(c.db, c.user["id"])
    return 200, progress_summary(c.db, c.user["id"])


# ---------------------------------------------------------------- quizzes

@route("GET", "/api/quizzes", "user")
def list_quizzes(c):
    return 200, {"quizzes": quiz_list(c.db, c.user["id"])}


@route("POST", "/api/quizzes/:id/start", "user")
def start_quiz(c):
    require_approved(c)
    quiz_id = int_param(c, "id")
    quiz = c.db.execute("SELECT q.id, m.slug FROM quizzes q JOIN modules m ON m.id = q.module_id WHERE q.id = ?",
                        (quiz_id,)).fetchone()
    if not quiz:
        raise ApiError(404, "Quiz not found")
    bank = [{"question": r["question"], "options": json.loads(r["options_json"]),
             "correct_index": r["correct_index"], "explanation": r["explanation"]}
            for r in c.db.execute("SELECT * FROM quiz_questions WHERE quiz_id = ? ORDER BY id", (quiz_id,))]
    questions = quizgen.build_session(quiz["slug"], bank)
    cur = c.db.execute("INSERT INTO quiz_sessions(user_id, quiz_id, questions_json) VALUES(?,?,?)",
                       (c.user["id"], quiz_id, json.dumps(questions)))
    # the answers stay on the server; the learner only receives the questions and options
    return 201, {"session_id": cur.lastrowid,
                 "questions": [{"n": i + 1, "question": q["question"], "options": q["options"]}
                               for i, q in enumerate(questions)]}


@route("POST", "/api/quizzes/submit", "user")
def submit_quiz_session(c):
    require_approved(c)
    b = c.json()
    sid = clean_int(b.get("session_id"), "session_id", 1, 10 ** 9)
    sess = c.db.execute("SELECT * FROM quiz_sessions WHERE id = ? AND user_id = ?", (sid, c.user["id"])).fetchone()
    if not sess:
        raise ApiError(404, "Quiz session not found")
    if sess["submitted"]:
        raise ApiError(409, "This quiz was already submitted. Start a new one.")
    questions = json.loads(sess["questions_json"])
    answers = b.get("answers")
    if not isinstance(answers, list) or len(answers) != len(questions):
        raise ApiError(400, f"Send exactly {len(questions)} answers")
    score, review = 0, []
    for q, a in zip(questions, answers):
        if a is not None and (isinstance(a, bool) or not isinstance(a, int) or not 0 <= a < len(q["options"])):
            raise ApiError(400, "Each answer must be an option number or null")
        correct = a == q["correct_index"]
        score += int(correct)
        review.append({"question": q["question"], "options": q["options"], "your_answer": a,
                       "correct_index": q["correct_index"], "correct": correct, "explanation": q["explanation"]})
    total = len(questions)
    quiz = c.db.execute("SELECT pass_mark FROM quizzes WHERE id = ?", (sess["quiz_id"],)).fetchone()
    uid = c.user["id"]
    c.db.execute("UPDATE quiz_sessions SET submitted = 1 WHERE id = ?", (sid,))
    prev = c.db.execute("SELECT best_score, attempts FROM quiz_results WHERE user_id = ? AND quiz_id = ?",
                        (uid, sess["quiz_id"])).fetchone()
    best = max(score, prev["best_score"]) if prev else score
    attempts = prev["attempts"] + 1 if prev else 1
    c.db.execute(
        "INSERT INTO quiz_results(user_id, quiz_id, best_score, total, attempts, updated_at) "
        "VALUES(?,?,?,?,?,?) ON CONFLICT(user_id, quiz_id) DO UPDATE SET "
        "best_score = excluded.best_score, total = excluded.total, attempts = excluded.attempts, "
        "updated_at = excluded.updated_at",
        (uid, sess["quiz_id"], best, total, attempts, iso_now()))
    percent = round(score / total * 100)
    return 200, {"score": score, "total": total, "percent": percent,
                 "passed": percent >= quiz["pass_mark"], "best_score": best,
                 "best_percent": round(best / total * 100), "attempts": attempts, "review": review}


@route("GET", "/api/assignments", "user")
def my_assignments(c):
    rows = c.db.execute(
        "SELECT * FROM assignments WHERE user_id = ? ORDER BY created_at DESC, id DESC",
        (c.user["id"],)).fetchall()
    return 200, {"assignments": [assignment_out(r) for r in rows]}


@route("POST", "/api/assignments", "user")
def submit_assignment(c):
    require_approved(c)
    b = c.json(limit=MAX_UPLOAD_BODY)
    week = clean_int(b.get("week"), "Week", 1, TOTAL_WEEKS)
    title = clean_text(b.get("title"), "Title", 3, 120)
    body = clean_text(b.get("body"), "Written answer", 0, 5000, required=False)
    filename = b.get("filename")
    file_b64 = b.get("file_base64")
    original = stored = None
    if filename or file_b64:
        if not isinstance(filename, str) or not isinstance(file_b64, str) or not filename or not file_b64:
            raise ApiError(400, "Attach both a file name and file data")
        original = safe_filename(filename)
        ext = os.path.splitext(original)[1].lower()
        if ext not in ALLOWED_EXT:
            raise ApiError(400, f"File type '{ext or 'none'}' is not allowed")
        try:
            data = base64.b64decode(file_b64, validate=True)
        except (binascii.Error, ValueError):
            raise ApiError(400, "File data is not valid base64")
        if not data:
            raise ApiError(400, "The file is empty")
        if len(data) > MAX_UPLOAD:
            raise ApiError(413, "The file is larger than 8 MB")
        reject_executable(data)
        stored = f"{uuid.uuid4().hex}{ext}"
        storage_for().put(stored, data)
    elif not body:
        raise ApiError(400, "Add a written answer or a file")
    cur = c.db.execute(
        "INSERT INTO assignments(user_id, week, title, body, filename, stored_path, status) "
        "VALUES(?,?,?,?,?,?,'submitted')",
        (c.user["id"], week, title, body, original, stored))
    row = c.db.execute("SELECT * FROM assignments WHERE id = ?", (cur.lastrowid,)).fetchone()
    return 201, {"assignment": assignment_out(row)}


@route("GET", "/api/assignments/:id/file", "user")
def download_assignment(c):
    row = c.db.execute("SELECT user_id, filename, stored_path FROM assignments WHERE id = ?",
                       (int_param(c, "id"),)).fetchone()
    if not row or not row["stored_path"]:
        raise ApiError(404, "File not found")
    if row["user_id"] != c.user["id"] and c.user["role"] != "admin":
        raise ApiError(403, "You can only download your own files")
    blob = storage_for().get(row["stored_path"])
    if blob is None:
        raise ApiError(404, "File not found")
    return Raw(blob, filename=row["filename"])


@route("GET", "/api/admin/assignments", "admin")
def admin_assignments(c):
    rows = c.db.execute(
        "SELECT a.*, u.name AS student_name, u.username FROM assignments a "
        "JOIN users u ON u.id = a.user_id "
        "ORDER BY CASE a.status WHEN 'submitted' THEN 0 ELSE 1 END, a.created_at ASC, a.id ASC").fetchall()
    return 200, {"assignments": [assignment_out(r) for r in rows]}


@route("POST", "/api/admin/assignments/:id/grade", "admin")
def grade_assignment(c):
    aid = int_param(c, "id")
    b = c.json()
    status = b.get("status")
    if status not in ("passed", "needs_work"):
        raise ApiError(400, "status must be passed or needs_work")
    raw_grade = b.get("grade")
    grade = None if raw_grade in (None, "") else clean_int(raw_grade, "Grade", 0, 100)
    feedback = clean_text(b.get("feedback"), "Feedback", 0, 2000, required=False)
    cur = c.db.execute("UPDATE assignments SET status = ?, grade = ?, feedback = ? WHERE id = ?",
                       (status, grade, feedback, aid))
    if cur.rowcount == 0:
        raise ApiError(404, "Assignment not found")
    return 200, {"ok": True}


# ---------------------------------------------------------- timetable

@route("GET", "/api/sessions", "user")
def my_sessions(c):
    today = dt.date.today().isoformat()
    rows = c.db.execute(
        "SELECT s.*, a.status AS my_status FROM class_sessions s "
        "LEFT JOIN attendance a ON a.session_id = s.id AND a.user_id = ? "
        "ORDER BY s.date, s.start_time, s.id", (c.user["id"],)).fetchall()
    sessions = []
    for r in rows:
        item = dict(r)
        item["is_past"] = r["date"] < today
        sessions.append(item)
    return 200, {"sessions": sessions, "attendance": attendance_summary(c.db, c.user["id"]), "today": today}


@route("POST", "/api/admin/sessions", "admin")
def create_session(c):
    b = c.json()
    week = clean_int(b.get("week"), "Week", 1, TOTAL_WEEKS)
    date = clean_date(b.get("date"))
    start = clean_time(b.get("start_time"), "Start time")
    end = clean_time(b.get("end_time"), "End time")
    if end <= start:
        raise ApiError(400, "End time must be after start time")
    location = clean_text(b.get("location"), "Location", 0, 120, required=False)
    lesson = c.db.execute("SELECT title FROM lessons WHERE week = ?", (week,)).fetchone()
    default_title = lesson["title"] if lesson else f"Week {week}"
    title = clean_text(b.get("title"), "Title", 1, 120, required=False) or default_title
    cur = c.db.execute(
        "INSERT INTO class_sessions(week, title, date, start_time, end_time, location) VALUES(?,?,?,?,?,?)",
        (week, title, date, start, end, location))
    row = c.db.execute("SELECT * FROM class_sessions WHERE id = ?", (cur.lastrowid,)).fetchone()
    return 201, {"session": dict(row)}


@route("POST", "/api/admin/sessions/bulk", "admin")
def bulk_sessions(c):
    b = c.json()
    start_date = clean_date(b.get("start_date"), "Week 1 date")
    start = clean_time(b.get("start_time"), "Start time")
    end = clean_time(b.get("end_time"), "End time")
    if end <= start:
        raise ApiError(400, "End time must be after start time")
    location = clean_text(b.get("location"), "Location", 0, 120, required=False)
    if c.db.execute("SELECT 1 FROM class_sessions LIMIT 1").fetchone():
        raise ApiError(409, "Sessions already exist. Delete them first, then generate again.")
    first = dt.date.fromisoformat(start_date)
    titles = {r["week"]: r["title"] for r in c.db.execute("SELECT week, title FROM lessons")}
    for week in range(1, TOTAL_WEEKS + 1):
        day = first + dt.timedelta(weeks=week - 1)
        c.db.execute(
            "INSERT INTO class_sessions(week, title, date, start_time, end_time, location) VALUES(?,?,?,?,?,?)",
            (week, titles.get(week, f"Week {week}"), day.isoformat(), start, end, location))
    return 201, {"created": TOTAL_WEEKS}


@route("DELETE", "/api/admin/sessions/:id", "admin")
def delete_session(c):
    cur = c.db.execute("DELETE FROM class_sessions WHERE id = ?", (int_param(c, "id"),))
    if cur.rowcount == 0:
        raise ApiError(404, "Session not found")
    return 200, {"ok": True}


@route("GET", "/api/admin/sessions/:id/attendance", "admin")
def get_attendance(c):
    sid = int_param(c, "id")
    session = c.db.execute("SELECT * FROM class_sessions WHERE id = ?", (sid,)).fetchone()
    if not session:
        raise ApiError(404, "Session not found")
    roster = c.db.execute(
        "SELECT u.id AS user_id, u.name, u.username, a.status FROM users u "
        "LEFT JOIN attendance a ON a.user_id = u.id AND a.session_id = ? "
        "WHERE u.role = 'student' ORDER BY u.name, u.id", (sid,)).fetchall()
    return 200, {"session": dict(session), "roster": [dict(r) for r in roster]}


@route("POST", "/api/admin/sessions/:id/attendance", "admin")
def set_attendance(c):
    sid = int_param(c, "id")
    if not c.db.execute("SELECT 1 FROM class_sessions WHERE id = ?", (sid,)).fetchone():
        raise ApiError(404, "Session not found")
    b = c.json()
    if b.get("mark_all") is not None:
        if b["mark_all"] not in ATTENDANCE_STATUSES:
            raise ApiError(400, "mark_all must be present, late or absent")
        records = [{"user_id": r["id"], "status": b["mark_all"]}
                   for r in c.db.execute("SELECT id FROM users WHERE role = 'student'")]
    else:
        records = b.get("records")
        if not isinstance(records, list):
            raise ApiError(400, "Send records or mark_all")
    for rec in records:
        if not isinstance(rec, dict):
            raise ApiError(400, "Each record must be an object")
        uid = clean_int(rec.get("user_id"), "user_id", 1, 10 ** 9)
        user = c.db.execute("SELECT role FROM users WHERE id = ?", (uid,)).fetchone()
        if not user or user["role"] != "student":
            raise ApiError(400, f"User {uid} is not a student")
        status = rec.get("status")
        if status is None:
            c.db.execute("DELETE FROM attendance WHERE session_id = ? AND user_id = ?", (sid, uid))
        elif status in ATTENDANCE_STATUSES:
            c.db.execute(
                "INSERT INTO attendance(session_id, user_id, status) VALUES(?,?,?) "
                "ON CONFLICT(session_id, user_id) DO UPDATE SET status = excluded.status",
                (sid, uid, status))
        else:
            raise ApiError(400, "status must be present, late, absent or null")
    return 200, {"ok": True, "updated": len(records)}


# ----------------------------------------------------------- announcements

@route("GET", "/api/announcements", "user")
def list_announcements(c):
    rows = c.db.execute("SELECT * FROM announcements ORDER BY created_at DESC, id DESC").fetchall()
    return 200, {"announcements": [dict(r) for r in rows]}


@route("POST", "/api/announcements", "admin")
def create_announcement(c):
    b = c.json()
    title = clean_text(b.get("title"), "Title", 3, 120)
    body = clean_text(b.get("body"), "Message", 1, 3000)
    cur = c.db.execute("INSERT INTO announcements(title, body) VALUES(?,?)", (title, body))
    row = c.db.execute("SELECT * FROM announcements WHERE id = ?", (cur.lastrowid,)).fetchone()
    return 201, {"announcement": dict(row)}


@route("DELETE", "/api/announcements/:id", "admin")
def delete_announcement(c):
    cur = c.db.execute("DELETE FROM announcements WHERE id = ?", (int_param(c, "id"),))
    if cur.rowcount == 0:
        raise ApiError(404, "Announcement not found")
    return 200, {"ok": True}


# ------------------------------------------------------------ certificate

@route("GET", "/api/certificate", "user")
def get_certificate(c):
    uid = c.user["id"]
    status = certificate_status(c.db, uid)
    sync_track_certificates(c.db, uid)
    track_titles = {t["key"]: t["title"] for t in content.TRACKS}
    tracks = [{"track": r["track"], "title": track_titles.get(r["track"], r["track"]), "code": r["code"],
               "issued_at": r["issued_at"]}
              for r in c.db.execute("SELECT track, code, issued_at FROM track_certificates "
                                    "WHERE user_id = ? ORDER BY issued_at", (uid,))]
    done = progress_summary(c.db, uid)["items"]
    courses = [{"key": f"k{r['id']}", "title": r["title"], "track": r["track"], "level": r["level"]}
               for r in c.db.execute("SELECT id, title, track, level FROM courses ORDER BY id")
               if done.get(f"k{r['id']}")]
    total_courses = c.db.execute("SELECT COUNT(*) FROM courses").fetchone()[0]
    return 200, {**status, "certificate": fetch_certificate(c.db, uid), "track_certificates": tracks,
                 "signatory": content.PROGRAMME["signatory"], "issuer": content.PROGRAMME["issuer"],
                 "transcript": {"completed": courses, "total": total_courses}}


def sync_track_certificates(db, uid):
    """Issue a track certificate for every track whose courses are all complete."""
    items = progress_summary(db, uid)["items"]
    for track in content.TRACKS:
        ids = [r["id"] for r in db.execute("SELECT id FROM courses WHERE track = ?", (track["key"],))]
        if not ids or not all(items.get(f"k{i}") for i in ids):
            continue
        if db.execute("SELECT 1 FROM track_certificates WHERE user_id = ? AND track = ?",
                      (uid, track["key"])).fetchone():
            continue
        db.execute("INSERT INTO track_certificates(user_id, track, code) VALUES(?,?,?)",
                   (uid, track["key"], new_certificate_code(db)))


@route("POST", "/api/certificate/claim", "user")
def claim_certificate(c):
    uid = c.user["id"]
    existing = fetch_certificate(c.db, uid)
    if existing:
        return 200, {"certificate": existing}
    if not certificate_status(c.db, uid)["eligible"]:
        raise ApiError(403, "Not yet eligible for a certificate")
    code = new_certificate_code(c.db)
    c.db.execute("INSERT INTO certificates(user_id, code, issued_by) VALUES(?,?,NULL)", (uid, code))
    return 201, {"certificate": fetch_certificate(c.db, uid)}


@route("POST", "/api/admin/users/:id/certificate", "admin")
def admin_issue_certificate(c):
    uid = int_param(c, "id")
    if not c.db.execute("SELECT 1 FROM users WHERE id = ?", (uid,)).fetchone():
        raise ApiError(404, "User not found")
    if not fetch_certificate(c.db, uid):
        code = new_certificate_code(c.db)
        c.db.execute("INSERT INTO certificates(user_id, code, issued_by) VALUES(?,?,?)",
                     (uid, code, c.user["id"]))
    return 200, {"certificate": fetch_certificate(c.db, uid)}


# ------------------------------------------------------------ admin users

@route("GET", "/api/admin/users", "admin")
def admin_users(c):
    rows = c.db.execute("SELECT id, name, username, role, created_at FROM users ORDER BY role, name, id").fetchall()
    users = []
    for r in rows:
        uid = r["id"]
        prog = progress_summary(c.db, uid)
        quiz = quiz_stats(c.db, uid)
        att = attendance_summary(c.db, uid)
        cert = c.db.execute("SELECT code FROM certificates WHERE user_id = ?", (uid,)).fetchone()
        passed = c.db.execute("SELECT COUNT(*) FROM assignments WHERE user_id = ? AND status = 'passed'",
                              (uid,)).fetchone()[0]
        users.append({
            "id": uid, "name": r["name"], "username": r["username"], "role": r["role"],
            "created_at": r["created_at"], "progress_percent": prog["percent"],
            "lessons_done": prog["lessons_done"], "modules_done": prog["modules_done"],
            "quizzes_attempted": quiz["attempted"], "quiz_average": quiz["average"],
            "attendance_percent": att["percent"],
            "attendance_low": r["role"] == "student" and att["below_required"],
            "assignments_passed": passed,
            "certificate_code": cert["code"] if cert else None,
        })
    students = [u for u in users if u["role"] == "student"]
    stats = {
        "users": len(users),
        "students": len(students),
        "admins": len(users) - len(students),
        "avg_progress": round(sum(u["progress_percent"] for u in students) / len(students)) if students else 0,
    }
    return 200, {"stats": stats, "users": users}


@route("POST", "/api/admin/users", "admin")
def admin_create_user(c):
    b = c.json()
    name = clean_text(b.get("name"), "Name", 2, 80)
    username = clean_username(b.get("username"))
    password = clean_password(b.get("password"))
    role = b.get("role", "student")
    if role not in ("student", "admin"):
        raise ApiError(400, "role must be student or admin")
    if c.db.execute("SELECT 1 FROM users WHERE username = ?", (username,)).fetchone():
        raise ApiError(409, "That username is already taken")
    cur = c.db.execute("INSERT INTO users(name, username, password_hash, role) VALUES(?,?,?,?)",
                       (name, username, hash_password(password), role))
    row = c.db.execute("SELECT * FROM users WHERE id = ?", (cur.lastrowid,)).fetchone()
    return 201, {"user": user_public(row)}


@route("POST", "/api/admin/users/:id/reset", "admin")
def admin_reset_password(c):
    uid = int_param(c, "id")
    password = clean_password(c.json().get("password"))
    if not c.db.execute("SELECT 1 FROM users WHERE id = ?", (uid,)).fetchone():
        raise ApiError(404, "User not found")
    c.db.execute("UPDATE users SET password_hash = ? WHERE id = ?", (hash_password(password), uid))
    c.db.execute("DELETE FROM sessions WHERE user_id = ?", (uid,))
    return 200, {"ok": True}


@route("DELETE", "/api/admin/users/:id", "admin")
def admin_delete_user(c):
    uid = int_param(c, "id")
    if uid == c.user["id"]:
        raise ApiError(400, "You cannot delete your own account")
    files = [r["stored_path"] for r in c.db.execute(
        "SELECT stored_path FROM assignments WHERE user_id = ? AND stored_path IS NOT NULL", (uid,))]
    cur = c.db.execute("DELETE FROM users WHERE id = ?", (uid,))
    if cur.rowcount == 0:
        raise ApiError(404, "User not found")
    for name in files:
        storage_for().delete(name)
    return 200, {"ok": True}


# ------------------------------------------------------------- seeding

# ----------------------------------------------------- library and projects

RESOURCE_KINDS = ("video", "material", "link")
URL_RE = re.compile(r"^https?://[^\s]{4,500}$")


@route("GET", "/api/projects", "user")
def list_projects(c):
    rows = c.db.execute("SELECT * FROM projects ORDER BY week, id").fetchall()
    return 200, {"projects": [with_ur({**dict(r), "deliverables": json.loads(r["deliverables"]),
                                       "skills": json.loads(r["skills"])},
                                      {"t": {"title": content_ur.PROJECT_TITLES.get(r["title"], "")}}, "t")
                              for r in rows]}


@route("GET", "/api/resources", "user")
def list_resources(c):
    rows = c.db.execute("SELECT * FROM resources ORDER BY week IS NULL, week, module_slug, id").fetchall()
    return 200, {"resources": [with_ur(dict(r), {"t": {"title": content_ur.RESOURCE_TITLES.get(r["title"], "")}}, "t")
                               if r["title"] in content_ur.RESOURCE_TITLES else dict(r) for r in rows]}


@route("POST", "/api/admin/resources", "admin")
def create_resource(c):
    b = c.json(limit=20000)
    kind = b.get("kind")
    if kind not in RESOURCE_KINDS:
        raise ApiError(400, "kind must be video, material or link")
    title = clean_text(b.get("title"), "Title", 3, 120)
    url = clean_text(b.get("url"), "Link", 0, 500, required=False) or None
    if url and not URL_RE.match(url):
        raise ApiError(400, "Link must start with http:// or https://")
    if kind in ("video", "link") and not url:
        raise ApiError(400, "Videos and links need a URL")
    if kind == "video" and ("/results?" in url or "search_query" in url):
        raise ApiError(400, "Paste the link of a specific video, not a search results page")
    body = clean_text(b.get("body"), "Notes", 0, 8000, required=False)
    if kind == "material" and not body and not url:
        raise ApiError(400, "Materials need notes or a link")
    week_raw = b.get("week")
    week = None if week_raw in (None, "") else clean_int(week_raw, "Week", 1, TOTAL_WEEKS)
    module = clean_text(b.get("module_slug"), "Module", 1, 60, required=False) or None
    if module and not c.db.execute("SELECT 1 FROM modules WHERE slug = ?", (module,)).fetchone():
        raise ApiError(400, "Unknown module")
    cur = c.db.execute(
        "INSERT INTO resources(kind, title, url, body, week, module_slug) VALUES(?,?,?,?,?,?)",
        (kind, title, url, body, week, module))
    row = c.db.execute("SELECT * FROM resources WHERE id = ?", (cur.lastrowid,)).fetchone()
    return 201, {"resource": dict(row)}


@route("DELETE", "/api/admin/resources/:id", "admin")
def delete_resource(c):
    cur = c.db.execute("DELETE FROM resources WHERE id = ?", (int_param(c, "id"),))
    if cur.rowcount == 0:
        raise ApiError(404, "Resource not found")
    return 200, {"ok": True}


def seed_library(conn):
    conn.execute("DELETE FROM resources WHERE kind = 'video' AND url LIKE '%search_query=%' "
                 "AND title LIKE 'Find a video:%'")
    # Each seeded item is applied once. Items already present (from an earlier install) are recorded,
    # not duplicated, and anything an admin deletes stays deleted.
    applied = {r["key"] for r in conn.execute("SELECT key FROM seed_marks")}
    for r in content.RESOURCES:
        key = f"res:{r['kind']}:{r['title']}"
        if key in applied:
            continue
        exists = conn.execute("SELECT 1 FROM resources WHERE kind = ? AND title = ?",
                              (r["kind"], r["title"])).fetchone()
        if not exists:
            conn.execute(
                "INSERT INTO resources(kind, title, url, body, week, module_slug) VALUES(?,?,?,?,?,?)",
                (r["kind"], r["title"], r.get("url"), r.get("body", ""), r.get("week"), r.get("module")))
        conn.execute("INSERT OR IGNORE INTO seed_marks(key) VALUES(?)", (key,))
    applied_courses = {r["key"] for r in conn.execute("SELECT key FROM seed_marks")}
    for x in content.COURSES:
        key = f"course:{x['title']}"
        if key in applied_courses:
            continue
        if not conn.execute("SELECT 1 FROM courses WHERE title = ?", (x["title"],)).fetchone():
            conn.execute(
                "INSERT INTO courses(track, level, title, summary, topics, hands_on) VALUES(?,?,?,?,?,?)",
                (x["track"], x["level"], x["title"], x["summary"], json.dumps(x["topics"]), x["hands_on"]))
        conn.execute("INSERT OR IGNORE INTO seed_marks(key) VALUES(?)", (key,))
    if conn.execute("SELECT COUNT(*) FROM ctf_challenges").fetchone()[0] == 0:
        for x in content.CTF_CHALLENGES:
            conn.execute(
                "INSERT INTO ctf_challenges(slug, title, category, difficulty, points, scenario, artifact, hint, "
                "flag_sha256) VALUES(?,?,?,?,?,?,?,?,?)",
                (x["slug"], x["title"], x["category"], x["difficulty"], x["points"], x["scenario"],
                 x["artifact"], x["hint"], hashlib.sha256(x["flag"].encode("utf-8")).hexdigest()))
    if conn.execute("SELECT COUNT(*) FROM events").fetchone()[0] == 0:
        for e in content.EVENTS:
            conn.execute(
                "INSERT INTO events(kind, title, organiser, starts_on, ends_on, location, url, note) "
                "VALUES(?,?,?,?,?,?,?,?)",
                (e["kind"], e["title"], e["organiser"], e["starts_on"], e["ends_on"], e["location"],
                 e["url"], e["note"]))
    conn.execute(
        "INSERT OR IGNORE INTO internship_settings(id, title, duration_months, guidelines, trainer_name, "
        "trainer_phone, trainer_email) VALUES(1, ?, ?, ?, ?, ?, ?)",
        (content.INTERNSHIP_DEFAULTS["title"], content.INTERNSHIP_DEFAULTS["duration_months"],
         content.INTERNSHIP_DEFAULTS["guidelines"], content.INTERNSHIP_DEFAULTS["trainer_name"],
         content.INTERNSHIP_DEFAULTS["trainer_phone"], content.INTERNSHIP_DEFAULTS["trainer_email"]))
    if conn.execute("SELECT COUNT(*) FROM internship_tasks").fetchone()[0] == 0:
        for task in content.INTERNSHIP_TASKS:
            conn.execute("INSERT INTO internship_tasks(month, title, description) VALUES(?,?,?)",
                         (task["month"], task["title"], task["description"]))
    if conn.execute("SELECT COUNT(*) FROM projects").fetchone()[0] == 0:
        for p in content.PROJECTS:
            conn.execute(
                "INSERT INTO projects(week, title, brief, deliverables, skills) VALUES(?,?,?,?,?)",
                (p["week"], p["title"], p["brief"], json.dumps(p["deliverables"]), json.dumps(p["skills"])))


# ------------------------------------------- badges, CTF, verification, events, news

@route("GET", "/api/badges", "user")
def get_badges(c):
    badges = badges_for(c.db, c.user["id"])
    for b in badges:
        if not b["earned"]:
            continue
        row = c.db.execute("SELECT token FROM badges_issued WHERE user_id = ? AND badge_id = ?",
                           (c.user["id"], b["id"])).fetchone()
        if row is None:
            token = secrets.token_urlsafe(12)
            c.db.execute("INSERT INTO badges_issued(user_id, badge_id, token) VALUES(?,?,?)",
                         (c.user["id"], b["id"], token))
            b["token"] = token
        else:
            b["token"] = row["token"]
    return 200, {"badges": badges, "earned": sum(1 for b in badges if b["earned"]), "total": len(badges)}


@route("GET", "/api/public/badge/:token", "public")
def public_badge(c):
    token = str(c.params.get("token", ""))
    if not re.fullmatch(r"[A-Za-z0-9_-]{10,30}", token):
        return 404, {"valid": False}
    row = c.db.execute(
        "SELECT bi.badge_id, bi.earned_at, u.name FROM badges_issued bi JOIN users u ON u.id = bi.user_id "
        "WHERE bi.token = ?", (token,)).fetchone()
    if not row:
        return 404, {"valid": False}
    return 200, {"valid": True, "badge_id": row["badge_id"], "holder": row["name"],
                 "earned_at": row["earned_at"], "issuer": content.PROGRAMME["issuer"]}


def badges_for(db, uid):
    items = progress_summary(db, uid)["items"]
    out = [{"id": f"week-{n}", "kind": "week", "n": n, "earned": bool(items.get(f"w{n}"))}
           for n in range(1, TOTAL_WEEKS + 1)]
    out += [{"id": f"module-{i}", "kind": "module", "n": i, "earned": bool(items.get(f"m{i}"))}
            for i in range(1, TOTAL_MODULES + 1)]
    for track in content.TRACKS:
        ids = [r["id"] for r in db.execute("SELECT id FROM courses WHERE track = ?", (track["key"],))]
        done = bool(ids) and all(items.get(f"k{i}") for i in ids)
        out.append({"id": f"track-{track['key']}", "kind": "track", "key": track["key"], "earned": done})
    out.append({"id": "cert", "kind": "cert", "earned": bool(fetch_certificate(db, uid))})
    solves = db.execute("SELECT COUNT(*) FROM ctf_solves WHERE user_id = ?", (uid,)).fetchone()[0]
    total = db.execute("SELECT COUNT(*) FROM ctf_challenges").fetchone()[0]
    out += [{"id": "ctf-1", "kind": "ctf", "n": 1, "earned": solves >= 1},
            {"id": "ctf-5", "kind": "ctf", "n": 5, "earned": solves >= 5},
            {"id": "ctf-all", "kind": "ctf", "n": 0, "earned": total > 0 and solves >= total}]
    return out


@route("GET", "/api/verify/:code", "public")
def verify_certificate(c):
    code = str(c.params.get("code", ""))
    if not re.fullmatch(r"PCSP-[0-9A-F]{8}", code):
        return 404, {"valid": False}
    row = c.db.execute(
        "SELECT c.code, c.issued_at, u.name, 'programme' AS kind, '' AS track FROM certificates c "
        "JOIN users u ON u.id = c.user_id WHERE c.code = ? "
        "UNION ALL SELECT t.code, t.issued_at, u.name, 'track' AS kind, t.track AS track FROM track_certificates t "
        "JOIN users u ON u.id = t.user_id WHERE t.code = ?", (code, code)).fetchone()
    if not row:
        return 404, {"valid": False}
    track_titles = {t["key"]: t["title"] for t in content.TRACKS}
    return 200, {"valid": True, "type": row["kind"], "code": row["code"], "name": row["name"],
                 "issued_at": row["issued_at"], "track_title": track_titles.get(row["track"], ""),
                 "programme": "Professional Cyber Security Programme", "issuer": content.PROGRAMME["issuer"],
                 "signatory": content.PROGRAMME["signatory"]}


@route("GET", "/api/ctf", "user")
def list_ctf(c):
    uid = c.user["id"]
    solved = {r["challenge_id"] for r in c.db.execute(
        "SELECT challenge_id FROM ctf_solves WHERE user_id = ?", (uid,))}
    counts = {r["challenge_id"]: r["n"] for r in c.db.execute(
        "SELECT challenge_id, COUNT(*) AS n FROM ctf_solves GROUP BY challenge_id")}
    challenges = []
    for r in c.db.execute("SELECT id, slug, title, category, difficulty, points, scenario, artifact, hint "
                          "FROM ctf_challenges ORDER BY id").fetchall():
        item = dict(r)
        item["solved"] = r["id"] in solved
        item["solves"] = counts.get(r["id"], 0)
        challenges.append(item)
    return 200, {"challenges": challenges,
                 "points": sum(x["points"] for x in challenges if x["solved"]),
                 "total_points": sum(x["points"] for x in challenges),
                 "platforms": content.CTF_PLATFORMS}


@route("POST", "/api/ctf/:id/submit", "user")
def submit_flag(c):
    require_approved(c)
    cid = int_param(c, "id")
    row = c.db.execute("SELECT id, points, flag_sha256 FROM ctf_challenges WHERE id = ?", (cid,)).fetchone()
    if not row:
        raise ApiError(404, "Challenge not found")
    flag = clean_text(c.json().get("flag"), "Flag", 1, 200)
    candidate = hashlib.sha256(flag.encode("utf-8")).hexdigest()
    if not hmac.compare_digest(candidate, row["flag_sha256"]):
        return 200, {"correct": False}
    uid = c.user["id"]
    if c.db.execute("SELECT 1 FROM ctf_solves WHERE user_id = ? AND challenge_id = ?", (uid, cid)).fetchone():
        return 200, {"correct": True, "already_solved": True, "points_awarded": 0}
    c.db.execute("INSERT INTO ctf_solves(user_id, challenge_id) VALUES(?,?)", (uid, cid))
    return 200, {"correct": True, "already_solved": False, "points_awarded": row["points"]}


@route("GET", "/api/ctf/leaderboard", "user")
def ctf_leaderboard(c):
    rows = c.db.execute(
        "SELECT u.name, COALESCE(SUM(ch.points), 0) AS points, COUNT(s.challenge_id) AS solves "
        "FROM users u LEFT JOIN ctf_solves s ON s.user_id = u.id "
        "LEFT JOIN ctf_challenges ch ON ch.id = s.challenge_id "
        "WHERE u.role = 'student' GROUP BY u.id ORDER BY points DESC, solves DESC, u.name LIMIT 20").fetchall()
    return 200, {"leaders": [dict(r) for r in rows]}


@route("GET", "/api/events", "user")
def list_events(c):
    rows = c.db.execute("SELECT * FROM events ORDER BY starts_on IS NULL, starts_on, id").fetchall()
    return 200, {"events": [dict(r) for r in rows]}


@route("POST", "/api/admin/events", "admin")
def create_event(c):
    b = c.json()
    kind = b.get("kind")
    if kind not in ("hackathon", "ctf"):
        raise ApiError(400, "kind must be hackathon or ctf")
    title = clean_text(b.get("title"), "Title", 3, 120)
    organiser = clean_text(b.get("organiser"), "Organiser", 0, 120, required=False)
    starts = clean_date(b.get("starts_on"), "Start date") if b.get("starts_on") else None
    ends = clean_date(b.get("ends_on"), "End date") if b.get("ends_on") else None
    location = clean_text(b.get("location"), "Location", 0, 120, required=False)
    url = clean_text(b.get("url"), "Link", 0, 500, required=False) or None
    if url and not URL_RE.match(url):
        raise ApiError(400, "Link must start with http:// or https://")
    note = clean_text(b.get("note"), "Note", 0, 500, required=False)
    cur = c.db.execute(
        "INSERT INTO events(kind, title, organiser, starts_on, ends_on, location, url, note) VALUES(?,?,?,?,?,?,?,?)",
        (kind, title, organiser, starts, ends, location, url, note))
    row = c.db.execute("SELECT * FROM events WHERE id = ?", (cur.lastrowid,)).fetchone()
    return 201, {"event": dict(row)}


@route("DELETE", "/api/admin/events/:id", "admin")
def delete_event(c):
    cur = c.db.execute("DELETE FROM events WHERE id = ?", (int_param(c, "id"),))
    if cur.rowcount == 0:
        raise ApiError(404, "Event not found")
    return 200, {"ok": True}


@route("POST", "/api/admin/videos/bulk", "admin")
def bulk_videos(c):
    """Paste one video per line: "week | link | optional title". A week's previous video is replaced."""
    b = c.json(limit=50000)
    lines = b.get("lines")
    if not isinstance(lines, list) or not lines or len(lines) > 60:
        raise ApiError(400, "Send 1 to 60 lines")
    lessons = {r["week"]: r["title"] for r in c.db.execute("SELECT week, title FROM lessons")}
    module_of = {r["week"]: r["slug"] for r in c.db.execute(
        "SELECT l.week, m.slug FROM lessons l JOIN modules m ON m.id = l.module_id")}
    results, accepted = [], {}
    for raw in lines:
        parts = [p.strip() for p in str(raw).split("|")]
        if len(parts) < 2 or not parts[0].isdigit():
            results.append({"line": raw, "ok": False, "error": "Use: week | link | optional title"})
            continue
        week, url = int(parts[0]), parts[1]
        title = parts[2][:120] if len(parts) > 2 and parts[2] else f"Video: {lessons.get(week, 'Week ' + str(week))}"
        if not 1 <= week <= TOTAL_WEEKS:
            results.append({"line": raw, "ok": False, "error": "Week must be 1 to 26"})
        elif not URL_RE.match(url):
            results.append({"line": raw, "ok": False, "error": "Link must start with https://"})
        elif "/results?" in url or "search_query" in url:
            results.append({"line": raw, "ok": False, "error": "Paste a specific video, not a search page"})
        else:
            accepted[week] = (url, title)
            results.append({"line": raw, "ok": True, "week": week})
    for week, (url, title) in accepted.items():
        c.db.execute("DELETE FROM resources WHERE kind = 'video' AND week = ?", (week,))
        c.db.execute("INSERT INTO resources(kind, title, url, body, week, module_slug) VALUES('video',?,?,'',?,?)",
                     (title, url, week, module_of.get(week)))
    covered = sorted(r["week"] for r in c.db.execute(
        "SELECT DISTINCT week FROM resources WHERE kind = 'video' AND week IS NOT NULL"))
    return 200, {"results": results, "saved": len(accepted), "covered_weeks": covered}


def clean_list(value, label, lo, hi, item_max):
    if not isinstance(value, list):
        raise ApiError(400, f"{label} must be a list of lines")
    items = [str(x).strip() for x in value if str(x).strip()]
    if not lo <= len(items) <= hi:
        raise ApiError(400, f"{label}: give {lo} to {hi} lines")
    if any(len(x) > item_max for x in items):
        raise ApiError(400, f"{label}: one line is too long")
    return items


@route("PUT", "/api/admin/lessons/:week", "admin")
def admin_edit_lesson(c):
    week = int_param(c, "week")
    b = c.json(limit=40000)
    title = clean_text(b.get("title"), "Title", 3, 120)
    topics = clean_list(b.get("topics"), "Topics", 1, 8, 200)
    lab = clean_text(b.get("lab_task"), "Lab task", 1, 1000)
    evidence = clean_text(b.get("evidence"), "Evidence", 1, 500)
    cur = c.db.execute("UPDATE lessons SET title = ?, topics = ?, lab_task = ?, evidence = ? WHERE week = ?",
                       (title, json.dumps(topics), lab, evidence, week))
    if cur.rowcount == 0:
        raise ApiError(404, "Lesson not found")
    return 200, {"ok": True}


@route("PUT", "/api/admin/courses/:id", "admin")
def admin_edit_course(c):
    cid = int_param(c, "id")
    b = c.json(limit=40000)
    title = clean_text(b.get("title"), "Title", 3, 120)
    summary = clean_text(b.get("summary"), "Summary", 3, 400)
    topics = clean_list(b.get("topics"), "Topics", 1, 8, 200)
    hands_on = clean_text(b.get("hands_on"), "Hands-on task", 3, 600)
    cur = c.db.execute("UPDATE courses SET title = ?, summary = ?, topics = ?, hands_on = ? WHERE id = ?",
                       (title, summary, json.dumps(topics), hands_on, cid))
    if cur.rowcount == 0:
        raise ApiError(404, "Course not found")
    return 200, {"ok": True}


@route("POST", "/api/admin/ctf", "admin")
def admin_add_ctf(c):
    b = c.json(limit=30000)
    title = clean_text(b.get("title"), "Title", 3, 120)
    category = clean_text(b.get("category"), "Category", 2, 40)
    difficulty = b.get("difficulty")
    if difficulty not in ("easy", "medium", "hard"):
        raise ApiError(400, "difficulty must be easy, medium or hard")
    points = clean_int(b.get("points"), "Points", 10, 500)
    scenario = clean_text(b.get("scenario"), "Scenario", 10, 1000)
    artifact = clean_text(b.get("artifact"), "Artifact", 1, 4000)
    hint = clean_text(b.get("hint"), "Hint", 1, 300)
    flag = clean_text(b.get("flag"), "Flag", 3, 200)
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:60] or "challenge"
    if c.db.execute("SELECT 1 FROM ctf_challenges WHERE slug = ?", (slug,)).fetchone():
        slug = f"{slug[:50]}-{secrets.token_hex(2)}"
    cur = c.db.execute(
        "INSERT INTO ctf_challenges(slug, title, category, difficulty, points, scenario, artifact, hint, flag_sha256) "
        "VALUES(?,?,?,?,?,?,?,?,?)",
        (slug, title, category, difficulty, points, scenario, artifact, hint,
         hashlib.sha256(flag.encode("utf-8")).hexdigest()))
    return 201, {"challenge_id": cur.lastrowid}


@route("DELETE", "/api/admin/ctf/:id", "admin")
def admin_delete_ctf(c):
    cur = c.db.execute("DELETE FROM ctf_challenges WHERE id = ?", (int_param(c, "id"),))
    if cur.rowcount == 0:
        raise ApiError(404, "Challenge not found")
    return 200, {"ok": True}


@route("GET", "/api/admin/registrations", "admin")
def list_registrations(c):
    status = c.query.get("status", "pending")
    if status not in ("pending", "approved", "rejected"):
        raise ApiError(400, "status must be pending, approved or rejected")
    rows = c.db.execute(
        "SELECT u.id, u.name, u.username, u.email, u.phone, u.cnic, u.approval_status, u.created_at, "
        "u.approved_at, e.enrolled_at FROM users u LEFT JOIN enrollments e ON e.user_id = u.id "
        "AND e.programme = 'pcsp' WHERE u.role = 'student' AND u.approval_status = ? ORDER BY u.created_at",
        (status,)).fetchall()
    out = []
    for r in rows:
        item = dict(r)
        item["phone"] = mask_phone(r["phone"] or "")
        item["cnic"] = mask_cnic(r["cnic"] or "")
        out.append(item)
    return 200, {"registrations": out}


@route("POST", "/api/admin/registrations/:id/reveal", "admin")
def reveal_identity(c):
    uid = int_param(c, "id")
    row = c.db.execute("SELECT phone, cnic, username FROM users WHERE id = ? AND role = 'student'", (uid,)).fetchone()
    if not row:
        raise ApiError(404, "Registration not found")
    audit(c.db, c.user["id"], "reveal_identity", row["username"], "phone and ID card viewed")
    return 200, {"phone": row["phone"] or "", "cnic": row["cnic"] or ""}


@route("POST", "/api/admin/registrations/:id/approve", "admin")
def approve_registration(c):
    uid = int_param(c, "id")
    row = c.db.execute("SELECT username FROM users WHERE id = ? AND role = 'student'", (uid,)).fetchone()
    if not row:
        raise ApiError(404, "Registration not found")
    c.db.execute("UPDATE users SET approval_status = 'approved', approved_by = ?, approved_at = ? WHERE id = ?",
                 (c.user["id"], iso_now(), uid))
    audit(c.db, c.user["id"], "approve_registration", row["username"])
    return 200, {"ok": True}


@route("POST", "/api/admin/registrations/:id/reject", "admin")
def reject_registration(c):
    uid = int_param(c, "id")
    reason = clean_text(c.json().get("reason"), "Reason", 3, 300)
    row = c.db.execute("SELECT username FROM users WHERE id = ? AND role = 'student'", (uid,)).fetchone()
    if not row:
        raise ApiError(404, "Registration not found")
    c.db.execute("UPDATE users SET approval_status = 'rejected', approved_by = ?, approved_at = ? WHERE id = ?",
                 (c.user["id"], iso_now(), uid))
    c.db.execute("DELETE FROM sessions WHERE user_id = ?", (uid,))
    audit(c.db, c.user["id"], "reject_registration", row["username"], reason)
    return 200, {"ok": True}


@route("GET", "/api/admin/audit", "admin")
def list_audit(c):
    rows = c.db.execute("SELECT a.id, a.at, a.action, a.target, a.detail, u.username AS actor "
                        "FROM audit_log a LEFT JOIN users u ON u.id = a.actor_id ORDER BY a.id DESC LIMIT 200").fetchall()
    return 200, {"entries": [dict(r) for r in rows]}


# ------------------------------------------------------------- internship

def internship_settings(db):
    return dict(db.execute("SELECT * FROM internship_settings WHERE id = 1").fetchone())


@route("GET", "/api/internship", "user")
def get_internship(c):
    uid = c.user["id"]
    tasks = [dict(r) for r in c.db.execute("SELECT id, month, title, description FROM internship_tasks ORDER BY month, id")]
    app_row = c.db.execute("SELECT status, applied_at, decided_at FROM internship_applications WHERE user_id = ?",
                           (uid,)).fetchone()
    subs = [dict(r) for r in c.db.execute(
        "SELECT id, task_id, status, feedback, filename, created_at FROM internship_submissions "
        "WHERE user_id = ? ORDER BY id DESC", (uid,))]
    approved_tasks = {x["task_id"] for x in subs if x["status"] == "approved"}
    return 200, {"settings": internship_settings(c.db), "tasks": tasks,
                 "application": dict(app_row) if app_row else None, "submissions": subs,
                 "approved_task_ids": sorted(approved_tasks), "total_tasks": len(tasks)}


@route("POST", "/api/internship/apply", "user")
def apply_internship(c):
    require_approved(c)
    c.db.execute("INSERT OR IGNORE INTO internship_applications(user_id, status) VALUES(?, 'pending')",
                 (c.user["id"],))
    row = c.db.execute("SELECT status FROM internship_applications WHERE user_id = ?", (c.user["id"],)).fetchone()
    return 200, {"status": row["status"]}


@route("POST", "/api/internship/tasks/:id/submit", "user")
def submit_internship_task(c):
    require_approved(c)
    task_id = int_param(c, "id")
    if not c.db.execute("SELECT 1 FROM internship_tasks WHERE id = ?", (task_id,)).fetchone():
        raise ApiError(404, "Task not found")
    app_row = c.db.execute("SELECT status FROM internship_applications WHERE user_id = ?", (c.user["id"],)).fetchone()
    if not app_row or app_row["status"] not in ("approved", "completed"):
        raise ApiError(403, "Your internship application must be approved before you submit tasks")
    b = c.json(limit=MAX_UPLOAD_BODY)
    body = clean_text(b.get("body"), "Notes", 0, 5000, required=False)
    filename, file_b64 = b.get("filename"), b.get("file_base64")
    original = stored = None
    if filename or file_b64:
        if not isinstance(filename, str) or not isinstance(file_b64, str) or not filename or not file_b64:
            raise ApiError(400, "Attach both a file name and file data")
        original, stored = store_upload(filename, file_b64)
    elif not body:
        raise ApiError(400, "Add notes or a file for this task")
    cur = c.db.execute(
        "INSERT INTO internship_submissions(user_id, task_id, body, filename, stored_path) VALUES(?,?,?,?,?)",
        (c.user["id"], task_id, body, original, stored))
    return 201, {"id": cur.lastrowid}


@route("GET", "/api/internship/submissions/:id/file", "user")
def internship_file(c):
    row = c.db.execute("SELECT user_id, filename, stored_path FROM internship_submissions WHERE id = ?",
                       (int_param(c, "id"),)).fetchone()
    if not row or not row["stored_path"]:
        raise ApiError(404, "File not found")
    if row["user_id"] != c.user["id"] and c.user["role"] != "admin":
        raise ApiError(403, "You can only download your own files")
    blob = storage_for().get(row["stored_path"])
    if blob is None:
        raise ApiError(404, "File not found")
    return Raw(blob, filename=row["filename"])


@route("PUT", "/api/admin/internship/settings", "admin")
def update_internship_settings(c):
    b = c.json(limit=20000)
    title = clean_text(b.get("title"), "Title", 5, 120)
    months = clean_int(b.get("duration_months"), "Duration (months)", 1, 12)
    guidelines = clean_text(b.get("guidelines"), "Guidelines", 10, 4000)
    trainer_name = clean_text(b.get("trainer_name"), "Trainer name", 2, 80)
    trainer_phone = clean_phone(b.get("trainer_phone"))
    trainer_email = clean_email(b.get("trainer_email"))
    if not trainer_email:
        raise ApiError(400, "Trainer email is required")
    c.db.execute(
        "UPDATE internship_settings SET title = ?, duration_months = ?, guidelines = ?, trainer_name = ?, "
        "trainer_phone = ?, trainer_email = ?, updated_at = ? WHERE id = 1",
        (title, months, guidelines, trainer_name, trainer_phone, trainer_email, iso_now()))
    audit(c.db, c.user["id"], "update_internship_settings", title)
    return 200, {"ok": True}


@route("GET", "/api/admin/internship", "admin")
def admin_internship(c):
    apps = [dict(r) for r in c.db.execute(
        "SELECT a.user_id, a.status, a.applied_at, u.name, u.username, u.email FROM internship_applications a "
        "JOIN users u ON u.id = a.user_id ORDER BY a.status, a.applied_at")]
    queue = [dict(r) for r in c.db.execute(
        "SELECT s.id, s.user_id, s.task_id, s.body, s.filename, s.stored_path IS NOT NULL AS has_file, s.status, "
        "s.feedback, s.created_at, u.name, u.username, t.month, t.title AS task_title FROM internship_submissions s "
        "JOIN users u ON u.id = s.user_id JOIN internship_tasks t ON t.id = s.task_id "
        "ORDER BY CASE s.status WHEN 'submitted' THEN 0 ELSE 1 END, s.created_at ASC")]
    return 200, {"applications": apps, "queue": queue, "settings": internship_settings(c.db)}


@route("POST", "/api/admin/internship/applications/:id", "admin")
def decide_internship(c):
    uid = int_param(c, "id")
    status = c.json().get("status")
    if status not in ("approved", "rejected"):
        raise ApiError(400, "status must be approved or rejected")
    if not c.db.execute("SELECT 1 FROM internship_applications WHERE user_id = ?", (uid,)).fetchone():
        raise ApiError(404, "Application not found")
    c.db.execute("UPDATE internship_applications SET status = ?, decided_at = ? WHERE user_id = ?",
                 (status, iso_now(), uid))
    audit(c.db, c.user["id"], "internship_decision", str(uid), status)
    return 200, {"ok": True}


@route("POST", "/api/admin/internship/submissions/:id/review", "admin")
def review_internship(c):
    sid = int_param(c, "id")
    b = c.json()
    status = b.get("status")
    if status not in ("approved", "needs_work"):
        raise ApiError(400, "status must be approved or needs_work")
    feedback = clean_text(b.get("feedback"), "Feedback", 0, 2000, required=False)
    row = c.db.execute("SELECT user_id FROM internship_submissions WHERE id = ?", (sid,)).fetchone()
    if not row:
        raise ApiError(404, "Submission not found")
    c.db.execute("UPDATE internship_submissions SET status = ?, feedback = ? WHERE id = ?", (status, feedback, sid))
    total = c.db.execute("SELECT COUNT(*) FROM internship_tasks").fetchone()[0]
    done = c.db.execute(
        "SELECT COUNT(DISTINCT task_id) FROM internship_submissions WHERE user_id = ? AND status = 'approved'",
        (row["user_id"],)).fetchone()[0]
    if total and done == total:
        c.db.execute("UPDATE internship_applications SET status = 'completed', decided_at = ? "
                     "WHERE user_id = ? AND status = 'approved'", (iso_now(), row["user_id"]))
    audit(c.db, c.user["id"], "internship_review", str(sid), status)
    return 200, {"ok": True, "completed_tasks": done, "total_tasks": total}


@route("GET", "/api/admin/export/users.csv", "admin")
def export_users(c):
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["id", "name", "username", "email", "role", "created_at", "phone_masked", "cnic_masked",
                     "approval_status", "enrolled_at", "enrolment_source",
                     "progress_percent", "courses_done", "quizzes_attempted", "quiz_average_percent",
                     "attendance_percent", "assignments_passed", "programme_certificate", "track_certificates"])
    for r in c.db.execute("SELECT u.*, e.enrolled_at, e.source FROM users u "
                          "LEFT JOIN enrollments e ON e.user_id = u.id AND e.programme = 'pcsp' ORDER BY u.id"):
        uid = r["id"]
        prog = progress_summary(c.db, uid)
        quiz = quiz_stats(c.db, uid)
        att = attendance_summary(c.db, uid)
        cert = c.db.execute("SELECT code FROM certificates WHERE user_id = ?", (uid,)).fetchone()
        tracks = ";".join(x["code"] for x in c.db.execute(
            "SELECT code FROM track_certificates WHERE user_id = ? ORDER BY track", (uid,)))
        passed = c.db.execute("SELECT COUNT(*) FROM assignments WHERE user_id = ? AND status = 'passed'",
                              (uid,)).fetchone()[0]
        writer.writerow([uid, r["name"], r["username"], r["email"] or "", r["role"], r["created_at"],
                         mask_phone(r["phone"] or ""), mask_cnic(r["cnic"] or ""), r["approval_status"],
                         r["enrolled_at"] or "", r["source"] or "", prog["percent"], prog["courses_done"],
                         quiz["attempted"], quiz["average"], att["percent"], passed,
                         cert["code"] if cert else "", tracks])
    return Raw(out.getvalue().encode("utf-8"), filename="vigilcore-learners.csv",
               content_type="text/csv; charset=utf-8")


# ----------------------------------------------------------- sign in with Gmail / GitHub

OAUTH_PROVIDERS = {
    "github": {"env": "GITHUB", "label": "GitHub",
               "authorize": "https://github.com/login/oauth/authorize",
               "token": "https://github.com/login/oauth/access_token",
               "userinfo": "https://api.github.com/user",
               "emails": "https://api.github.com/user/emails",
               "scope": "read:user user:email"},
    "google": {"env": "GOOGLE", "label": "Google (Gmail)",
               "authorize": "https://accounts.google.com/o/oauth2/v2/auth",
               "token": "https://oauth2.googleapis.com/token",
               "userinfo": "https://openidconnect.googleapis.com/v1/userinfo",
               "emails": None,
               "scope": "openid email profile"},
}


def oauth_config(provider):
    """Return (client_id, client_secret) when the provider is configured, otherwise None."""
    env = OAUTH_PROVIDERS[provider]["env"]
    cid, secret = os.environ.get(f"{env}_CLIENT_ID", ""), os.environ.get(f"{env}_CLIENT_SECRET", "")
    return (cid, secret) if cid and secret else None


def oauth_url(provider, key):
    """Provider endpoint. OAUTH_TEST_HOST, when set, points these calls at a local stand-in (used by tests)."""
    host = os.environ.get("OAUTH_TEST_HOST")
    if host:
        return f"{host.rstrip('/')}/{provider}/{key}"
    return OAUTH_PROVIDERS[provider][key]


def public_base(handler):
    configured = os.environ.get("PUBLIC_URL", "").rstrip("/")
    if configured:
        return configured
    return f"http://{handler.headers.get('Host', 'localhost')}"


def http_json(url, data=None, headers=None):
    body = urllib.parse.urlencode(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, headers={"User-Agent": "VigilCoreAcademy/1.0", **(headers or {})})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read(200000) or b"{}")


@route("GET", "/api/oauth/providers", "public")
def oauth_providers(c):
    return 200, {"providers": [{"id": p, "label": OAUTH_PROVIDERS[p]["label"]}
                               for p in OAUTH_PROVIDERS if oauth_config(p)]}


@route("GET", "/api/oauth/:provider/start", "public")
def oauth_start(c):
    provider = str(c.params.get("provider", ""))
    if provider not in OAUTH_PROVIDERS or not oauth_config(provider):
        raise ApiError(404, "That sign-in option is not enabled")
    client_id, _ = oauth_config(provider)
    state = secrets.token_urlsafe(24)
    redirect_uri = f"{public_base(c.handler)}/api/oauth/{provider}/callback"
    query = urllib.parse.urlencode({"client_id": client_id, "redirect_uri": redirect_uri,
                                    "scope": OAUTH_PROVIDERS[provider]["scope"], "state": state,
                                    "response_type": "code"})
    return Redirect(f"{oauth_url(provider, 'authorize')}?{query}",
                    cookies=[cookie_named("pcsp_oauth", state, 600)])


@route("GET", "/api/oauth/:provider/callback", "public")
def oauth_callback(c):
    provider = str(c.params.get("provider", ""))
    if provider not in OAUTH_PROVIDERS or not oauth_config(provider):
        raise ApiError(404, "That sign-in option is not enabled")
    state = c.query.get("state", "")
    expected = read_cookie(c.handler, "pcsp_oauth")
    clear = cookie_named("pcsp_oauth", "", 0)
    if not state or not expected or not hmac.compare_digest(state, expected) or not c.query.get("code"):
        return Redirect("/#/login?error=state", cookies=[clear])
    client_id, client_secret = oauth_config(provider)
    try:
        redirect_uri = f"{public_base(c.handler)}/api/oauth/{provider}/callback"
        token = http_json(oauth_url(provider, "token"), data={
            "client_id": client_id, "client_secret": client_secret, "code": c.query["code"],
            "redirect_uri": redirect_uri, "grant_type": "authorization_code"},
            headers={"Accept": "application/json"}).get("access_token")
        if not token:
            raise ValueError("no access token")
        auth = {"Authorization": f"Bearer {token}", "Accept": "application/json"}
        profile = http_json(oauth_url(provider, "userinfo"), headers=auth)
        if provider == "github":
            provider_id = str(profile["id"])
            name = profile.get("name") or profile.get("login") or "GitHub user"
            username_hint = profile.get("login") or "github"
            email = None
            for item in http_json(oauth_url(provider, "emails"), headers=auth) or []:
                if item.get("primary") and item.get("verified"):
                    email = item.get("email")
        else:
            if not profile.get("email_verified", False):
                return Redirect("/#/login?error=unverified", cookies=[clear])
            provider_id = str(profile["sub"])
            name = profile.get("name") or "Google user"
            username_hint = (profile.get("email") or "google").split("@")[0]
            email = profile.get("email")
    except Exception:  # provider unreachable or refused the code
        return Redirect("/#/login?error=provider", cookies=[clear])
    uid = find_or_create_oauth_user(c.db, provider, provider_id, name, username_hint, email)
    enroll(c.db, uid, provider)
    token_value = secrets.token_urlsafe(32)
    expires = (now_utc() + dt.timedelta(seconds=SESSION_SECONDS)).strftime(TS_FORMAT)
    c.db.execute("INSERT INTO sessions(token, user_id, expires_at) VALUES(?,?,?)", (token_value, uid, expires))
    return Redirect("/#/dashboard", cookies=[cookie_header(token_value, SESSION_SECONDS), clear])


def find_or_create_oauth_user(db, provider, provider_id, name, username_hint, email):
    link = db.execute("SELECT user_id FROM oauth_accounts WHERE provider = ? AND provider_id = ?",
                      (provider, provider_id)).fetchone()
    if link:
        return link["user_id"]
    email = email.strip().lower() if email else None
    user = db.execute("SELECT id FROM users WHERE lower(email) = ?", (email,)).fetchone() if email else None
    if user is None:
        base = re.sub(r"[^a-z0-9_.-]", "", username_hint.lower())[:24] or "learner"
        username = base if len(base) >= 3 else f"{base}-learner"
        while db.execute("SELECT 1 FROM users WHERE username = ?", (username,)).fetchone():
            username = f"{base[:20]}-{secrets.token_hex(2)}"
        uid = db.execute("INSERT INTO users(name, username, password_hash, role, email) VALUES(?,?,?,'student',?)",
                         (name[:80], username, hash_password(secrets.token_urlsafe(24)), email)).lastrowid
    else:
        uid = user["id"]
    db.execute("INSERT INTO oauth_accounts(provider, provider_id, user_id, email) VALUES(?,?,?,?)",
               (provider, provider_id, uid, email))
    return uid


def cookie_named(name, value, max_age):
    parts = [f"{name}={value}", "Path=/", "HttpOnly", "SameSite=Lax", f"Max-Age={max_age}"]
    if COOKIE_SECURE:
        parts.append("Secure")
    return "; ".join(parts)


def read_cookie(handler, name):
    jar = SimpleCookie()
    try:
        jar.load(handler.headers.get("Cookie", ""))
    except Exception:
        return None
    morsel = jar.get(name)
    return morsel.value if morsel and morsel.value else None


class Redirect:
    def __init__(self, location, cookies=()):
        self.location = location
        self.cookies = list(cookies)


NEWS_STATUS = {"last_refresh": None, "feeds": []}
NEWS_LOCK = threading.Lock()
DEFAULT_NEWS_FEEDS = ",".join([
    "attacks|https://www.bleepingcomputer.com/feed/",
    "attacks|https://krebsonsecurity.com/feed/",
    "attacks|https://feeds.feedburner.com/TheHackersNews",
    "vulnerabilities|https://www.cisa.gov/cybersecurity-advisories/all.xml",
    "vulnerabilities|https://api.msrc.microsoft.com/update-guide/RSS",
])
NEWS_MAX_BYTES = 2 * 1024 * 1024


def local_name(tag):
    return str(tag).split("}")[-1].lower()


def fetch_feed(url):
    """Return (ok, error, items) for one RSS or Atom feed. Only http(s) feeds are read."""
    if not re.match(r"^https?://", url):
        return False, "Feed URL must be http or https", []
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "VigilCoreAcademy/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = resp.read(NEWS_MAX_BYTES + 1)
        if len(data) > NEWS_MAX_BYTES:
            return False, "Feed is larger than 2 MB", []
        root = ET.fromstring(data)
    except Exception as err:  # network, TLS or XML problems: reported, never fatal
        return False, str(err)[:200], []
    source = next((((el.text or "").strip() for el in root.iter() if local_name(el.tag) == "title")), url)
    items = []
    for el in root.iter():
        if local_name(el.tag) not in ("item", "entry"):
            continue
        title = link = published = ""
        for child in el:
            name = local_name(child.tag)
            if name == "title" and not title:
                title = (child.text or "").strip()
            elif name == "link" and not link:
                link = (child.get("href") or child.text or "").strip()
            elif name in ("pubdate", "published", "updated") and not published:
                published = (child.text or "").strip()[:40]
        if title and URL_RE.match(link):
            items.append({"source": source[:120], "title": title[:300], "link": link, "published": published})
    return True, "", items[:100]


def parse_feed_spec(spec):
    """"category|url" or just "url" (category 'general')."""
    if "|" in spec:
        category, url = spec.split("|", 1)
        return category.strip().lower() or "general", url.strip()
    return "general", spec.strip()


def refresh_news():
    specs = os.environ.get("NEWS_FEEDS", DEFAULT_NEWS_FEEDS).split(",")
    results = []
    conn = connect()
    try:
        for spec in [x.strip() for x in specs if x.strip()]:
            category, url = parse_feed_spec(spec)
            ok, err, items = fetch_feed(url)
            results.append({"url": url, "category": category, "ok": ok, "error": err, "items": len(items)})
            for it in items:
                conn.execute("INSERT OR IGNORE INTO news_items(source, title, link, published, category) "
                             "VALUES(?,?,?,?,?)", (it["source"], it["title"], it["link"], it["published"], category))
        conn.execute("DELETE FROM news_items WHERE id NOT IN "
                     "(SELECT id FROM news_items ORDER BY id DESC LIMIT 1000)")
        conn.commit()
    finally:
        conn.close()
    with NEWS_LOCK:
        NEWS_STATUS["last_refresh"] = iso_now()
        NEWS_STATUS["feeds"] = results
    return results


@route("POST", "/api/admin/news", "admin")
def admin_post_news(c):
    b = c.json()
    title = clean_text(b.get("title"), "Title", 5, 300)
    link = clean_text(b.get("link"), "Link", 0, 500, required=False)
    if link and not URL_RE.match(link):
        raise ApiError(400, "Link must start with http:// or https://")
    source = clean_text(b.get("source"), "Source", 2, 120, required=False) or "VigilCore Academy"
    category = str(b.get("category") or "general").strip().lower()
    if category not in ("attacks", "vulnerabilities", "ai", "policy", "general"):
        raise ApiError(400, "category must be attacks, vulnerabilities, ai, policy or general")
    link = link or f"manual:{secrets.token_hex(8)}"  # unique key for items without a web link
    cur = c.db.execute("INSERT INTO news_items(source, title, link, published, category) VALUES(?,?,?,?,?)",
                       (source, title, link, iso_now(), category))
    audit(c.db, c.user["id"], "post_news", title[:80], category)
    return 201, {"id": cur.lastrowid}


@route("DELETE", "/api/admin/news/:id", "admin")
def admin_delete_news(c):
    cur = c.db.execute("DELETE FROM news_items WHERE id = ?", (int_param(c, "id"),))
    if cur.rowcount == 0:
        raise ApiError(404, "Item not found")
    return 200, {"ok": True}


def background_news():
    interval = float(os.environ.get("NEWS_REFRESH_MINUTES", "10")) * 60
    while True:
        try:
            refresh_news()
        except Exception:
            traceback.print_exc()
        if interval <= 0:
            return
        time.sleep(interval)


@route("GET", "/api/cron/news", "public")
def cron_news(c):
    """Refreshes the news feeds on a schedule. Vercel sends the CRON_SECRET as a bearer token."""
    secret = os.environ.get("CRON_SECRET", "")
    supplied = c.handler.headers.get("Authorization", "")
    if not secret or not hmac.compare_digest(supplied, f"Bearer {secret}"):
        raise ApiError(401, "Not authorised")
    return 200, {"feeds": refresh_news()}


@route("GET", "/api/news", "user")
def get_news(c):
    rows = c.db.execute("SELECT source, title, link, published, category FROM news_items "
                        "ORDER BY id DESC LIMIT 200").fetchall()
    with NEWS_LOCK:
        feeds = [dict(f) for f in NEWS_STATUS["feeds"]]
        last = NEWS_STATUS["last_refresh"]
    if c.user["role"] != "admin":
        feeds = [{"ok": f["ok"], "items": f["items"]} for f in feeds]
    return 200, {"items": [dict(r) for r in rows], "status": {"last_refresh": last, "feeds": feeds}}


@route("POST", "/api/admin/news/refresh", "admin")
def admin_refresh_news(c):
    return 200, {"feeds": refresh_news()}


def seed(conn):
    if conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        if PRODUCTION:
            if len(ADMIN_PASSWORD) < 12:
                raise SystemExit("PRODUCTION=1 needs ADMIN_PASSWORD set (at least 12 characters) "
                                 "before the first start.")
            admin_password = ADMIN_PASSWORD
        else:
            admin_password = ADMIN_PASSWORD or "Admin@123"
        conn.execute("INSERT INTO users(name, username, password_hash, role) VALUES(?,?,?,'admin')",
                     ("Administrator", "admin", hash_password(admin_password)))
        if CREATE_DEMO_STUDENT:
            conn.execute("INSERT INTO users(name, username, password_hash, role) VALUES(?,?,?,'student')",
                         ("Demo Student", "student", hash_password("Student@123")))
    if conn.execute("SELECT COUNT(*) FROM modules").fetchone()[0] == 0:
        module_ids = {}
        for m in content.MODULES:
            cur = conn.execute(
                "INSERT INTO modules(slug, title, phase, week_start, week_end, outcomes, tools, extended_content) "
                "VALUES(?,?,?,?,?,?,?,?)",
                (m["slug"], m["title"], m["phase"], m["week_start"], m["week_end"],
                 json.dumps(m["outcomes"]), json.dumps(m["tools"]), m["extended"]))
            module_ids[m["slug"]] = cur.lastrowid
        for lesson in content.LESSONS:
            conn.execute(
                "INSERT INTO lessons(module_id, week, title, topics, lab_task, evidence) VALUES(?,?,?,?,?,?)",
                (module_ids[lesson["module"]], lesson["week"], lesson["title"],
                 json.dumps(lesson["topics"]), lesson["lab"], lesson["evidence"]))
        for quiz in content.QUIZZES:
            cur = conn.execute("INSERT INTO quizzes(module_id, title, pass_mark) VALUES(?,?,60)",
                               (module_ids[quiz["module"]], quiz["title"]))
            for q in quiz["questions"]:
                conn.execute(
                    "INSERT INTO quiz_questions(quiz_id, question, options_json, correct_index, explanation) "
                    "VALUES(?,?,?,?,?)",
                    (cur.lastrowid, q["q"], json.dumps(q["options"]), q["answer"], q["why"]))


def migrate(conn):
    """Bring a database from an earlier version up to date. Safe to run on every start."""
    def columns(table):
        return conn.columns(table)
    cols = columns("users")
    additions = {
        "email": "ALTER TABLE users ADD COLUMN email TEXT",
        "full_name": "ALTER TABLE users ADD COLUMN full_name TEXT",
        "phone": "ALTER TABLE users ADD COLUMN phone TEXT",
        "cnic": "ALTER TABLE users ADD COLUMN cnic TEXT",
        "approval_status": "ALTER TABLE users ADD COLUMN approval_status TEXT NOT NULL DEFAULT 'approved'",
        "approved_by": "ALTER TABLE users ADD COLUMN approved_by INTEGER",
        "approved_at": "ALTER TABLE users ADD COLUMN approved_at TEXT",
        "failed_logins": "ALTER TABLE users ADD COLUMN failed_logins INTEGER NOT NULL DEFAULT 0",
        "locked_until": "ALTER TABLE users ADD COLUMN locked_until TEXT",
        "last_login": "ALTER TABLE users ADD COLUMN last_login TEXT",
    }
    for name, statement in additions.items():
        if name not in cols:
            conn.execute(statement)
    conn.execute("CREATE UNIQUE INDEX IF NOT EXISTS users_email ON users(lower(email)) WHERE email IS NOT NULL")
    conn.execute("CREATE UNIQUE INDEX IF NOT EXISTS users_cnic ON users(cnic) WHERE cnic IS NOT NULL")
    if "category" not in columns("news_items"):
        conn.execute("ALTER TABLE news_items ADD COLUMN category TEXT NOT NULL DEFAULT 'general'")
    conn.execute("INSERT OR IGNORE INTO enrollments(user_id, programme, source) "
                 "SELECT id, 'pcsp', 'existing' FROM users")


_READY = {"done": False}
_READY_LOCK = threading.Lock()


def ensure_ready():
    """Create the schema and seed content once. Safe to call on every request."""
    if _READY["done"]:
        return
    with _READY_LOCK:
        if not _READY["done"]:
            init_db()
            _READY["done"] = True


def init_db():
    global DATA_DIR, UPLOAD_DIR
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
    except OSError:  # read-only filesystem (some serverless hosts): fall back to temporary storage
        DATA_DIR = Path("/tmp/vigilcore-data")
        UPLOAD_DIR = DATA_DIR / "uploads"
        DATA_DIR.mkdir(parents=True, exist_ok=True)
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    conn = connect()
    try:
        # serverless instances may start together: only one runs the schema and seed at a time
        conn.execute("SELECT pg_advisory_xact_lock(724291)")
        conn.executescript(SCHEMA)
        migrate(conn)
        seed(conn)
        seed_library(conn)
        conn.commit()
    finally:
        conn.close()


# ------------------------------------------------------------- HTTP handler

class PortalHandler(BaseHTTPRequestHandler):
    server_version = "CyberPortal"
    sys_version = ""

    def log_message(self, fmt, *args):
        if os.environ.get("PORTAL_LOG") == "1":
            super().log_message(fmt, *args)

    def do_GET(self):
        self._handle("GET")

    def do_POST(self):
        self._handle("POST")

    def do_PUT(self):
        self._handle("PUT")

    def do_DELETE(self):
        self._handle("DELETE")

    def _security_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "same-origin")
        self.send_header("Content-Security-Policy", CSP)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Permissions-Policy", "camera=(), microphone=(), geolocation=(), payment=()")
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("X-Permitted-Cross-Domain-Policies", "none")

    def _session_token(self):
        jar = SimpleCookie()
        try:
            jar.load(self.headers.get("Cookie", ""))
        except Exception:
            return None
        morsel = jar.get(SESSION_COOKIE)
        return morsel.value if morsel and morsel.value else None

    def _handle(self, method):
        ensure_ready()
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        if parsed.path.rstrip("/") in ("/api/index", "/api/index.py") and "route" in params:
            # a rewrite (Vercel) hands the real path over in ?route=; restore it
            real = "/" + params.pop("route")[-1].lstrip("/")
            parsed = parsed._replace(path=real, query=urlencode({k: v[-1] for k, v in params.items()}))
        path = parsed.path.rstrip("/") or "/"
        if path != "/healthz" and not path.startswith("/api/"):
            return self._static(method, path)

        if method in ("POST", "PUT", "DELETE") and self.headers.get("Content-Length") not in (None, "0"):
            ctype = (self.headers.get("Content-Type") or "").split(";")[0].strip().lower()
            if ctype != "application/json":
                return self._json(415, {"error": "Send request bodies as application/json"})

        query = {k: v[-1] for k, v in parse_qs(parsed.query).items()}
        matched, path_seen = None, False
        for m, rx, fn, auth in ROUTES:
            found = rx.match(path)
            if not found:
                continue
            path_seen = True
            if m == method:
                matched = (fn, auth, found.groupdict())
                break
        if matched is None:
            status = 405 if path_seen else 404
            return self._json(status, {"error": "Method not allowed" if path_seen else "Not found"})

        fn, auth, params = matched
        token = self._session_token()
        db = connect()
        try:
            user = find_user_by_token(db, token) if token else None
            if auth != "public" and user is None:
                raise ApiError(401, "Please log in")
            if auth == "admin" and user["role"] != "admin":
                raise ApiError(403, "Admin access only")
            ctx = Ctx(self, db, user, token, query, params)
            result = fn(ctx)
            db.commit()
            if isinstance(result, Raw):
                return self._raw(result)
            if isinstance(result, Redirect):
                return self._redirect(result)
            status, payload = result
            return self._json(status, payload, ctx.cookies)
        except ApiError as err:
            db.rollback()
            return self._json(err.status, {"error": err.message})
        except storagemod.StorageError:
            db.rollback()
            return self._json(503, {"error": "File storage is temporarily unavailable. Try again shortly."})
        except dbmod.IntegrityError:
            db.rollback()
            return self._json(409, {"error": "That conflicts with existing data"})
        except Exception:
            db.rollback()
            traceback.print_exc()
            return self._json(500, {"error": "Internal server error"})
        finally:
            db.close()

    def _json(self, status, payload, cookies=()):
        body = json.dumps(payload, default=str).encode("utf-8")
        self.send_response(status)
        self._security_headers()
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        for value in cookies:
            self.send_header("Set-Cookie", value)
        self.end_headers()
        self.wfile.write(body)

    def _redirect(self, r):
        self.send_response(302)
        self._security_headers()
        self.send_header("Location", r.location)
        self.send_header("Content-Length", "0")
        for value in r.cookies:
            self.send_header("Set-Cookie", value)
        self.end_headers()

    def _raw(self, raw):
        self.send_response(200)
        self._security_headers()
        self.send_header("Content-Type", raw.content_type)
        self.send_header("Content-Length", str(len(raw.data)))
        self.send_header("Content-Disposition", f'attachment; filename="{raw.filename}"')
        self.end_headers()
        self.wfile.write(raw.data)

    def _static(self, method, path):
        if method != "GET":
            return self._json(404, {"error": "Not found"})
        root = STATIC_DIR.resolve()
        target = (root / path.lstrip("/")).resolve() if path != "/" else root / "index.html"
        if not target.is_relative_to(root) or not target.is_file():
            target = root / "index.html"
        data = target.read_bytes()
        ctype = mimetypes.guess_type(str(target))[0] or "application/octet-stream"
        cache = "no-store" if target.name == "index.html" else "public, max-age=300"
        if ctype.startswith("text/"):
            ctype += "; charset=utf-8"
        self.send_response(200)
        self._security_headers()
        self.send_header("Cache-Control", cache)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def make_server(host=None, port=None):
    host = host or os.environ.get("HOST", "127.0.0.1")
    port = int(port or os.environ.get("PORT", "8000"))
    return ThreadingHTTPServer((host, port), PortalHandler)


# Exported for hosts that look for a top-level handler (for example Python serverless runtimes).
handler = PortalHandler


def main():
    try:
        ensure_ready()
    except RuntimeError as err:
        raise SystemExit(str(err))
    threading.Thread(target=background_news, daemon=True).start()
    server = make_server()
    host, port = server.server_address[:2]
    shown = "localhost" if host in ("127.0.0.1", "0.0.0.0") else host
    print(f"VigilCore Academy running at http://{shown}:{port}  (database: {dbmod.describe()}, files: {DATA_DIR})", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    if sys.version_info < (3, 9):
        raise SystemExit("Python 3.9 or newer is required")
    main()
