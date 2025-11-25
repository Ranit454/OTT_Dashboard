@echo off
REM Quick Git Setup Script for Windows
REM This helps you set up Git and push to GitHub

echo ========================================
echo OTT Dashboard - Git Setup Helper
echo ========================================
echo.

REM Check if Git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed!
    echo Please install Git from: https://git-scm.com/download/win
    pause
    exit /b 1
)

echo Git is installed!
echo.

REM Check if already a git repo
if exist .git (
    echo Git repository already initialized.
) else (
    echo Initializing Git repository...
    git init
    echo Done!
)

echo.
echo ========================================
echo Next Steps:
echo ========================================
echo.
echo 1. Create a GitHub repository:
echo    - Go to https://github.com
echo    - Click "New repository"
echo    - Name it (e.g., ott-analytics-dashboard)
echo    - Make it PUBLIC (required for free Streamlit Cloud)
echo    - Click "Create repository"
echo.
echo 2. Copy your repository URL (e.g., https://github.com/USERNAME/REPO.git)
echo.
echo 3. Run these commands (replace YOUR_URL with your GitHub URL):
echo.
echo    git add .
echo    git commit -m "Initial commit - OTT Analytics Dashboard"
echo    git remote add origin YOUR_URL
echo    git branch -M main
echo    git push -u origin main
echo.
echo 4. Then deploy to Streamlit Cloud (see DEPLOYMENT.md)
echo.
pause

