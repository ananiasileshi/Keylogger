@echo off
REM ============================================================
REM  LAUNCH THE REAL-TIME KEYLOGGER DEMO (Windows, YOUR OWN PC)
REM  Double-click this file to start the live capture demo.
REM  No install needed - uses built-in Windows APIs only.
REM  ESC stops it. Captures YOUR OWN typing only.
REM ============================================================
cd /d "%~dp0"
python src\keylogger_win_demo.py
echo.
echo The demo has ended. The keystroke log is saved in this folder.
pause
