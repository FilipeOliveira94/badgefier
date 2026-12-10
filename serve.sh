#!/usr/bin/env sh
# Build the data files and serve Badgefier at http://localhost:8000
set -e
cd "$(dirname "$0")"
python3 build.py
python3 -m http.server 8000 --directory site
