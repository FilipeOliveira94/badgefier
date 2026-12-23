@echo off
rem Build the data files and serve Badgefier at http://localhost:4321 (needs Node 22)
cd /d "%~dp0"
python build.py || exit /b 1
cd web
if not exist node_modules call npm ci || exit /b 1
npm run dev
