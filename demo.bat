@echo off
cd /d "%~dp0"
python -X utf8 -m src.demo
if errorlevel 1 (
    pause
    exit /b 1
)
pause
