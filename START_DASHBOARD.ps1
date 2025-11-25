# Simple script to start the dashboard
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Starting OTT Analytics Dashboard..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Activate virtual environment
& ".\venv\Scripts\Activate.ps1"

# Run the dashboard
streamlit run src/app.py

