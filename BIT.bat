@echo off
title BIT - Burry Intelligence Tracker

REM ============================================
REM Ir a la carpeta del proyecto
REM ============================================

cd /d "C:\00_ProyectosClaude\BIT"

REM ============================================
REM Activar entorno virtual (si existe)
REM ============================================

if exist ".venv\Scripts\activate.bat" (
    call ".venv\Scripts\activate.bat"
)

REM ============================================
REM Ejecutar BIT
REM ============================================

python main.py

echo.
echo ============================================
echo Presione una tecla para salir...
echo ============================================

pause > nul