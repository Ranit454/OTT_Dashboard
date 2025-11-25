@echo off
echo ========================================
echo Starting OTT Analytics Dashboard...
echo ========================================
echo.

REM Activate virtual environment and run dashboard
call venv\Scripts\activate.bat
streamlit run src/app.py

pause

