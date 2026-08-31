<<<<<<< HEAD
@echo off
setlocal EnableExtensions
cd /d "%~dp0"

set "VENV=.venv"
set "PY=%VENV%\Scripts\python.exe"
set "PYW=%VENV%\Scripts\pythonw.exe"

if not exist "%PY%" (
    py -3.12 -m venv "%VENV%" 2>nul || py -3.11 -m venv "%VENV%" 2>nul || python -m venv "%VENV%"
    if errorlevel 1 goto :erro
)

"%PY%" -m pip install --disable-pip-version-check --quiet -r requirements.txt
if errorlevel 1 goto :erro

start "" "%PYW%" main.py
exit /b 0

:erro
echo Nao foi possivel preparar o TypeForge.
pause
exit /b 1
=======
@echo off
setlocal EnableExtensions
cd /d "%~dp0"
title TypeForge 2.0.1

set "VENV=.venv"
set "PY=%VENV%\Scripts\python.exe"
set "PYW=%VENV%\Scripts\pythonw.exe"

if not exist "%PY%" (
    py -3.12 -m venv "%VENV%" 2>nul || py -3.11 -m venv "%VENV%" 2>nul || python -m venv "%VENV%"
    if errorlevel 1 goto :erro
)

"%PY%" -m pip install --disable-pip-version-check --quiet -r requirements.txt
if errorlevel 1 goto :erro

start "" "%PYW%" main.py
exit /b 0

:erro
echo Nao foi possivel preparar o TypeForge.
pause
exit /b 1
>>>>>>> fb11a00 (Hotfix 2.0.1)
