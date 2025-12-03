# Quick Server Start Guide

## Simple Start (Auto Port Selection)

The server will automatically use port 8003 if available, or 8004 if 8003 is busy.

### Option 1: Use Restart Script (PowerShell)
```powershell
.\restart_server.bat
```

### Option 2: Direct Python Command
```powershell
py -3.12 run_server.py
```

Or with full path:
```powershell
C:\Users\Dell\AppData\Local\Programs\Python\Python312\python.exe run_server.py
```

## Verify Server is Running

After starting, check which port was selected:

```powershell
netstat -ano | findstr ":8003.*LISTENING"
netstat -ano | findstr ":8004.*LISTENING"
```

Or test the health endpoint:
- Port 8003: http://localhost:8003/health
- Port 8004: http://localhost:8004/health

## Important Notes

- Server auto-selects: 8003 → 8004 (if 8003 busy)
- If using port 8004, update frontend to use `http://localhost:8004/generate-docs`
- Server runs with Python 3.12 (required for CrewAI compatibility)
- Extended timeouts: 30 minutes for long-running tasks

## Stop Server

Press `Ctrl+C` in the server terminal, or:
```powershell
.\stop_server.bat
```

