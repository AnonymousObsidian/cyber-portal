#!/usr/bin/env python3
"""Back up the portal's database and uploaded files.

PostgreSQL (Supabase): runs pg_dump in custom format. DATABASE_URL must be set and you need
pg_dump installed (PostgreSQL client tools). Supabase also keeps its own backups; a copy you
hold yourself protects against mistakes that the platform cannot undo.

Uploaded files are archived as a .tar.gz.

Usage:
    DATABASE_URL="postgresql://..." python3 scripts/backup.py
    python3 scripts/backup.py                 # writes to ./backups
    python3 scripts/backup.py /path/to/dir    # custom destination
    BACKUP_KEEP=30 python3 scripts/backup.py  # keep the 30 newest backups (default 30)
"""
import datetime as dt
import os
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = Path(os.environ.get("DATA_DIR", ROOT / "data")).resolve()
UPLOADS = DATA_DIR / "uploads"
KEEP = int(os.environ.get("BACKUP_KEEP", "30"))
DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()


def dump_postgres(dest, stamp):
    if not shutil.which("pg_dump"):
        raise SystemExit("pg_dump is not installed. Install the PostgreSQL client tools, then run again.")
    out = dest / f"portal-{stamp}.dump"
    subprocess.run(["pg_dump", "--format=custom", "--no-owner", "--file", str(out), DATABASE_URL], check=True)
    return out


def main():
    if not DATABASE_URL.startswith(("postgres://", "postgresql://")):
        raise SystemExit("DATABASE_URL must be set to your PostgreSQL connection string (for example Supabase).")
    dest = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("BACKUP_DIR", ROOT / "backups")).resolve()
    dest.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    db_out = dump_postgres(dest, stamp)

    uploads_out = dest / f"uploads-{stamp}.tar.gz"
    with tarfile.open(uploads_out, "w:gz") as tar:
        if UPLOADS.exists():
            tar.add(UPLOADS, arcname="uploads")

    for pattern in ("portal-*.dump", "uploads-*.tar.gz"):
        files = sorted(dest.glob(pattern))
        for old in files[:-KEEP] if KEEP > 0 else []:
            old.unlink()

    print(f"Database backup: {db_out}")
    print(f"Uploads backup:  {uploads_out}")


if __name__ == "__main__":
    main()
