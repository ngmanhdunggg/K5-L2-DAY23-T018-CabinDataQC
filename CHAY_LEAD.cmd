@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Chua co .venv. Hay tao moi truong theo README.
  exit /b 1
)
".venv\Scripts\python.exe" src\chay_lead.py
if errorlevel 1 exit /b 1
