@echo off
chcp 65001
title DesignTinker Editor

echo ========================================
echo   DesignTinker Editor
echo ========================================
echo.

cd /d "%~dp0"

.venv\Scripts\python.exe backend/app.py
