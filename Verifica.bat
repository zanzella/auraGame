@echo off
setlocal
set "RADICE=%~dp0"
set "PYTHON=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if not exist "%PYTHON%" set "PYTHON=python"
"%PYTHON%" "%RADICE%scripts\gioco.py" verifica
set "ESITO=%ERRORLEVEL%"
echo.
pause
exit /b %ESITO%
