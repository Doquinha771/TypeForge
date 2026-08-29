@echo off
setlocal EnableExtensions
cd /d "%~dp0"

call GERAR_PORTATIL.bat
if errorlevel 1 goto :erro

set "ISCC=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
if not exist "%ISCC%" set "ISCC=%ProgramFiles%\Inno Setup 6\ISCC.exe"

if not exist "%ISCC%" (
    echo Inno Setup 6 nao encontrado.
    pause
    exit /b 2
)

"%ISCC%" installer.iss
if errorlevel 1 goto :erro

echo Setup criado em release.
pause
exit /b 0

:erro
echo Falha ao gerar o Setup.
pause
exit /b 1
