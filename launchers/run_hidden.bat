@echo off
REM Alternative silent launcher using Windows API
REM This creates a shortcut that hides the console window

cd /d "%~dp0.."

REM Use pythonw.exe instead of python.exe to run without console window
where pythonw >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    pythonw src\main.py
) else (
    REM If pythonw.exe not found, try with python.exe hidden
    python src\main.py
)
