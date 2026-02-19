@echo off
cd /d "%~dp0"
echo ========================================
echo Installing Python packages...
echo ========================================
echo.
echo Current directory: %CD%
echo.
python --version
if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)
echo.
pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo ========================================
    echo ERROR: Installation failed!
    echo ========================================
    pause
    exit /b 1
)
echo.
echo ========================================
echo Installation complete!
echo ========================================
echo.
echo You can now run RUN_APP.bat to start the application
echo.
pause
