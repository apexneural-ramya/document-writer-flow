# PowerShell script to start the server
Write-Host "Stopping any existing processes on ports 8003 and 8004..." -ForegroundColor Yellow

# Stop processes on port 8003
$port8003 = netstat -ano | findstr ":8003.*LISTENING"
if ($port8003) {
    $pid = ($port8003 -split '\s+')[-1]
    if ($pid) {
        Write-Host "Stopping process PID $pid on port 8003"
        taskkill /PID $pid /F 2>$null
    }
}

# Stop processes on port 8004
$port8004 = netstat -ano | findstr ":8004.*LISTENING"
if ($port8004) {
    $pid = ($port8004 -split '\s+')[-1]
    if ($pid) {
        Write-Host "Stopping process PID $pid on port 8004"
        taskkill /PID $pid /F 2>$null
    }
}

Start-Sleep -Seconds 2

Write-Host "`nStarting server with Python 3.12..." -ForegroundColor Green
Write-Host "Server will auto-select port 8003 or 8004" -ForegroundColor Cyan
Write-Host ""

$pythonPath = "C:\Users\Dell\AppData\Local\Programs\Python\Python312\python.exe"
$scriptPath = "run_server.py"

if (Test-Path $pythonPath) {
    & $pythonPath $scriptPath
} else {
    Write-Host "Python 3.12 not found at: $pythonPath" -ForegroundColor Red
    Write-Host "Trying with: py -3.12" -ForegroundColor Yellow
    py -3.12 $scriptPath
}

