@echo off
echo ========================================
echo LLM Red Teaming Tool - Quick Start
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Python not found! Please install Python 3.9+
    pause
    exit /b 1
)

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt -q

REM Run tests
echo.
echo Running tests...
python -m pytest tests/ -v

echo.
echo ========================================
echo Setup complete!
echo.
echo To run the Web UI:
echo   python app.py
echo.
echo Then open http://localhost:7860
echo ========================================
pause
