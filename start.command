#!/usr/bin/env bash
# Start the portal on macOS or Linux. Requires Python 3.9+.
cd "$(dirname "$0")"
exec python3 server.py
