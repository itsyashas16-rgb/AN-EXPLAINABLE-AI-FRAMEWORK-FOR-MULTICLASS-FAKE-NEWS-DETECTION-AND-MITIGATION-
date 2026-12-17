@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (echo Create the environment first: py -3.10 -m venv .venv & exit /b 1)
start "News Assessment API" cmd /k ".venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000"
timeout /t 3 /nobreak >nul
start "News Assessment UI" cmd /k ".venv\Scripts\python.exe -m streamlit run frontend\app.py --server.port 8501"
echo Backend: http://127.0.0.1:8000/docs
echo Frontend: http://127.0.0.1:8501
