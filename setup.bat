@echo off
echo Windows Text-to-Speech Setup
echo =============================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo Installing required Python packages...
python -m pip install --upgrade pip
python -m pip install pyttsx3

REM Try to install pydub and dependencies for Python 3.13+
echo Installing audio processing packages...
python -m pip install pydub
python -m pip install pyaudioop

echo.
echo Running Windows setup script...
python setup_windows.py

echo.
echo Setup complete! You can now run:
echo   python main.py
echo.
pause
