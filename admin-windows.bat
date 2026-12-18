@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (py admin.py) else (python admin.py)
pause
