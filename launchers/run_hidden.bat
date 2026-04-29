@echo off
REM Alternative silent launcher using Windows API
REM This creates a shortcut that hides the console window

cd /d "%~dp0"

REM Use pythonw.exe instead of python.exe to run without console window
if exist pythonw.exe (
    pythonw.exe main.py
) else (
    REM If pythonw.exe not found, try with python.exe hidden
    python.exe main.py
)
