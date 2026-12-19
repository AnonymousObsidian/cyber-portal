#!/usr/bin/env python3
"""Copy an existing SQLite portal database into PostgreSQL (for example Supabase).

Usage:
    DATABASE_URL="postgresql://..." python3 scripts/sqlite_to_postgres.py data/portal.db

The target database is created with the portal's schema first. The script refuses to run if the target
already holds learner data, unless you pass --replace (which empties the target tables first).
Row ids are kept, so every link between tables still holds, and identity sequences are reset afterwards.
"""
import argparse
import os
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Parents before children, so foreign keys are satisfied as rows are copied.
ORDER = [
    "users", "sessions", "modules", "lessons", "quizzes", "quiz_questions", "courses", "progress",
    "quiz_results", "quiz_sessions", "assignments", "announcements", "class_sessions", "attendance",
    "certificates", "track_certificates", "ctf_challenges", "ctf_solves", "events", "news_items",
    "resources", "projects", "enrollments", "oauth_accounts", "badges_issued", "audit_log",
    "internship_settings", "internship_tasks", "internship_applications", "internship_submissions",
    "seed_marks",
]
ID_TABLES = {"users", "modules", "lessons", "quizzes", "quiz_sessions", "assignments", "announcements",
             "class_sessions", "events", "ctf_challenges", "resources", "news_items", "projects", "courses",
             "internship_tasks", "internship_submissions", "audit_log"}


def migrate(sqlite_path, target_url, replace=False):
    """Copy every table from the SQLite file into the PostgreSQL target. Returns {table: rows copied}."""
    os.environ["DATABASE_URL"] = target_url
    sys.path.insert(0, str(ROOT))
    import server  # imported after DATABASE_URL is set, so the PostgreSQL backend is selected

    db = server.connect()
    db.executescript(server.SCHEMA)
    server.migrate(db)
    db.commit()
    pg = db.conn

    present = [t for t in ORDER if pg.execute(
        "SELECT to_regclass(%s) IS NOT NULL", (f"public.{t}",)).fetchone()[0]]
    counts = {t: pg.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in present}
    if any(counts.get(t) for t in ("users", "assignments", "quiz_sessions") if t in counts):
        if not replace:
            raise SystemExit("The target already holds learner data. Use --replace to empty it first.")
        pg.execute("TRUNCATE " + ", ".join(present) + " RESTART IDENTITY CASCADE")
        pg.commit()

    src = sqlite3.connect(sqlite_path)
    src.row_factory = sqlite3.Row
    copied = {}
    for table in present:
        exists = src.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone()
        if not exists:
            copied[table] = 0
            continue
        source_cols = [r["name"] for r in src.execute(f"PRAGMA table_info({table})")]
        target_cols = db.columns(table)
        cols = [c for c in source_cols if c in target_cols]
        rows = src.execute(f"SELECT {', '.join(cols)} FROM {table}").fetchall()
        if rows:
            placeholders = ", ".join(["%s"] * len(cols))
            with pg.cursor() as cursor:
                cursor.executemany(f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({placeholders}) "
                                   f"ON CONFLICT DO NOTHING", [tuple(r) for r in rows])
        copied[table] = len(rows)
        if table in ID_TABLES:
            pg.execute(f"SELECT setval(pg_get_serial_sequence('{table}', 'id'), "
                       f"COALESCE((SELECT MAX(id) FROM {table}), 1), (SELECT MAX(id) IS NOT NULL FROM {table}))")
    pg.commit()
    src.close()
    db.close()
    return copied


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("sqlite_path", help="path to the SQLite portal database (data/portal.db)")
    parser.add_argument("--target", default=os.environ.get("DATABASE_URL", ""),
                        help="PostgreSQL URL (defaults to DATABASE_URL)")
    parser.add_argument("--replace", action="store_true", help="empty the target tables before copying")
    args = parser.parse_args()
    if not args.target.startswith(("postgres://", "postgresql://")):
        raise SystemExit("Give a PostgreSQL URL with --target or DATABASE_URL.")
    if not Path(args.sqlite_path).is_file():
        raise SystemExit(f"No SQLite file at {args.sqlite_path}")
    result = migrate(args.sqlite_path, args.target, replace=args.replace)
    for table, rows in result.items():
        print(f"{table:24s} {rows}")
    print("Done. Start the portal with DATABASE_URL set and check /healthz.")
