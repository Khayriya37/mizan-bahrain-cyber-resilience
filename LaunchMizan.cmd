@echo off
cd /d "%~dp0"
where pythonw >nul 2>&1
if errorlevel 1 (
  python -B server.py
) else (
  start "" pythonw -B server.py
)
