@echo off
title NOURISH App
cd /d "%~dp0"

:: 1. Launch Streamlit silently in background
start /min "" "C:\Users\Lenovo\AppData\Local\Programs\Python\Python314\python.exe" -m streamlit run app.py --server.port 8501 --server.headless true

:: 2. Wait 2 seconds for the server to spin up
timeout /t 2 /nobreak >nul

:: 3. Launch in standalone native App Window mode (no browser address bar)
start msedge --app=http://localhost:8501 2>nul || start chrome --app=http://localhost:8501 2>nul || start http://localhost:8501
