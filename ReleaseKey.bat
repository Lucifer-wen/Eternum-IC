@echo off
rem Eternum-IC - your release key: setup / status / forget / public
rem (developer tool, see tools\release_key.py)
setlocal
cd /d "%~dp0"
set "PY=%~dp0..\..\lib\py3-windows-x86_64\python.exe"
if not exist "%PY%" (
    echo The game's Python was not found - put the mod in Eternum's game folder.
    pause
    exit /b 1
)
"%PY%" tools\release_key.py %*
set RC=%ERRORLEVEL%
echo.
pause
exit /b %RC%
