#!/usr/bin/env sh
# Build the data files and serve Badgefier at http://localhost:4321 (needs Node 22)
set -e
cd "$(dirname "$0")"
python3 build.py
cd web
[ -d node_modules ] || npm ci
npm run dev
