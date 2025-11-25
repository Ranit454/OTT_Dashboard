@echo off
title OTT Analytics Dashboard
color 0A
echo.
echo ========================================
echo    OTT ANALYTICS DASHBOARD
echo ========================================
echo.
echo Starting your dashboard...
echo Please wait...
echo.
echo Your dashboard will open in your browser!
echo.
echo To stop: Close this window or press Ctrl+C
echo.
echo ========================================
echo.

REM Use the Python from virtual environment directly
venv\Scripts\python.exe -m streamlit run src/app.py

pause

