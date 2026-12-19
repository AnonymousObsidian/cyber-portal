@echo off
rem Double-click to start the portal on Windows. Requires Python 3.9+ (python.org).
cd /d "%~dp0"
where py >nul 2>nul && (py -3 server.py) || (python server.py)
echo.
echo The server has stopped. Press any key to close this window.
pause >nul
