@echo off
:: Batch file to run setup_autorun.py as Administrator
:: Right-click this file and select "Run as Administrator"

echo Checking for administrator privileges...

:: Check if running as admin
net session >nul 2>&1
if %errorLevel% == 0 (
    echo Running with administrator privileges...
    echo.
    cd /d "%~dp0"
    python setup_autorun.py
    pause
) else (
    echo.
    echo ERROR: This script must be run as Administrator!
    echo.
    echo Please right-click this file and select "Run as Administrator"
    echo.
    pause
    exit /b 1
)

