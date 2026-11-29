@echo off
title NOURISH — Personalised Nutrition & Lifestyle Companion
cd /d "%~dp0"
echo ========================================================
echo   Launching NOURISH Web Application...
echo   Eat well. Explore more. Grow a little.
echo ========================================================
echo.

where python >nul 2>nul
if %ERRORLEVEL% equ 0 (
    python -m streamlit run app.py
) else (
    "C:\Users\Lenovo\AppData\Local\Programs\Python\Python314\python.exe" -m streamlit run app.py
)

pause
