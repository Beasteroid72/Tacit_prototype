@echo off
rem Start the Tacit desktop app. Double-click this file on Windows.
cd /d "%~dp0"

python run.py
if errorlevel 1 (
    rem Python is missing or a dependency failed: use the bundled app instead.
    if exist "dist\tacit_demo.exe" (
        start "" "dist\tacit_demo.exe"
    ) else (
        echo.
        echo Tacit could not start. Install Python 3 from https://python.org,
        echo then run:  pip install -r requirements.txt
        pause
    )
)
