@echo off
cd /d "%~dp0"
python build.py || exit /b 1
python -m http.server 8000 --directory site
