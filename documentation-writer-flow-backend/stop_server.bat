@echo off
echo Stopping any process on port 8003...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8003.*LISTENING"') do (
    echo Stopping process PID: %%a
    taskkill /PID %%a /F
)
timeout /t 1 /nobreak >nul
echo Done. Port 8003 should now be free.

