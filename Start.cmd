@echo off
setlocal
cd /d "%~dp0"
set PYGAME_HIDE_SUPPORT_PROMPT=1
if exist runtime\python.exe (
  runtime\python.exe -B Python\main.py
) else (
  python Python\main.py
)
if errorlevel 1 pause
