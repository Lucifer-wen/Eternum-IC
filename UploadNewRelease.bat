@echo off
rem Eternum-IC - builds the zip and publishes it as the latest GitHub release
rem (developer tool, see tools\release.py)
setlocal
cd /d "%~dp0"
call :findpython || goto :nopython
"%PY%" tools\release.py
set RC=%ERRORLEVEL%
echo.
pause
exit /b %RC%

:findpython
rem The game's own Python first: it has everything the tools need.
set "PY=%~dp0..\..\lib\py3-windows-x86_64\python.exe"
if exist "%PY%" exit /b 0
for %%P in (python.exe py.exe) do (
    where %%P >nul 2>nul && (set "PY=%%P" & exit /b 0)
)
exit /b 1

:nopython
echo No Python found. Put the mod in Eternum's game folder (it uses the game's Python).
pause
exit /b 1
