"""Vercel entry point. Every request is routed here by vercel.json, and the portal handles the rest."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from server import handler  # noqa: E402,F401  (Vercel looks for a `handler` class)
