"""Where uploaded files (student work, internship files) are kept.

On Vercel the disk is temporary, so uploads go to a private Supabase Storage bucket. Locally (and in Docker)
they stay in the data folder. Files are never served directly: the portal checks who is asking and then
returns the bytes itself.

Environment:
  SUPABASE_URL          https://YOUR_PROJECT_REF.supabase.co
  SUPABASE_SERVICE_KEY  the service-role key (server-side only; never send it to a browser)
  SUPABASE_BUCKET       private bucket name (default: vigilcore-uploads)
"""
import os
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


class StorageError(Exception):
    """Supabase Storage could not be reached or refused the request."""


class LocalStorage:
    def __init__(self, root):
        self.root = Path(root)

    def put(self, name, data):
        self.root.mkdir(parents=True, exist_ok=True)
        (self.root / name).write_bytes(data)

    def get(self, name):
        path = self.root / name
        return path.read_bytes() if path.is_file() else None

    def delete(self, name):
        try:
            (self.root / name).unlink()
        except FileNotFoundError:
            pass


class SupabaseStorage:
    def __init__(self, url, key, bucket):
        self.base = f"{url.rstrip('/')}/storage/v1/object/{urllib.parse.quote(bucket)}"
        self.key = key

    def _headers(self, **extra):
        return {"Authorization": f"Bearer {self.key}", "apikey": self.key, **extra}

    def put(self, name, data):
        req = urllib.request.Request(f"{self.base}/{urllib.parse.quote(name)}", data=data, method="POST",
                                     headers=self._headers(**{"Content-Type": "application/octet-stream",
                                                              "x-upsert": "true"}))
        self._send(req)

    def _send(self, req):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read()
        except (urllib.error.URLError, OSError) as err:
            raise StorageError(str(err)[:200]) from err

    def get(self, name):
        req = urllib.request.Request(f"{self.base}/{urllib.parse.quote(name)}", headers=self._headers())
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read()
        except urllib.error.HTTPError as err:
            if err.code == 404:
                return None
            raise StorageError(f"HTTP {err.code}") from err
        except (urllib.error.URLError, OSError) as err:
            raise StorageError(str(err)[:200]) from err

    def delete(self, name):
        req = urllib.request.Request(f"{self.base}/{urllib.parse.quote(name)}", method="DELETE",
                                     headers=self._headers())
        try:
            with urllib.request.urlopen(req, timeout=30):
                pass
        except urllib.error.HTTPError as err:
            if err.code != 404:
                raise StorageError(f"HTTP {err.code}") from err
        except (urllib.error.URLError, OSError) as err:
            raise StorageError(str(err)[:200]) from err


def make_storage(local_root):
    url = os.environ.get("SUPABASE_URL", "").strip()
    key = os.environ.get("SUPABASE_SERVICE_KEY", "").strip()
    if url and key:
        return SupabaseStorage(url, key, os.environ.get("SUPABASE_BUCKET", "vigilcore-uploads"))
    return LocalStorage(local_root)
