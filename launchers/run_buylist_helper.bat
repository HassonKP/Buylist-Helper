@echo off
REM BuyList Helper Desktop Launcher
REM This batch file launches the BuyList Helper app from anywhere

cd /d "%~dp0.."
python src\main.py
pause
