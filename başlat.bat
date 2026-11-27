@echo off
cd /d "%~dp0"
start "" /B python run.py --vram low --port 7870
timeout /t 4 /nobreak >nul
start "" http://127.0.0.1:7870
