@echo off
echo Stopping any process on port 8003...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8003.*LISTENING"') do (
    echo Stopping process PID: %%a
    taskkill /PID %%a /F >nul 2>&1
)

echo Stopping any process on port 8004...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8004.*LISTENING"') do (
    echo Stopping process PID: %%a
    taskkill /PID %%a /F >nul 2>&1
)

timeout /t 2 /nobreak >nul

echo Starting server with Python 3.12 (will auto-select port 8003 or 8004)...
C:\Users\Dell\AppData\Local\Programs\Python\Python312\python.exe run_server.py

