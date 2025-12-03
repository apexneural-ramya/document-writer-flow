# Quick Start Guide - Backend API Server

## Start the Server

### Option 1: Restart Script (Recommended - Stops Old Server First)

**PowerShell:**
```powershell
.\restart_server.bat
```

**Command Prompt:**
```cmd
restart_server.bat
```

### Option 2: Manual Steps

**Step 1: Stop Old Server (if running)**

**PowerShell:**
```powershell
.\stop_server.bat
```

**Command Prompt:**
```cmd
stop_server.bat
```

**Step 2: Start Server**

```powershell
py -3.12 run_server.py
```

## Important: PowerShell Syntax

In PowerShell, you **MUST** use `.\` prefix to run batch files:
- ✅ Correct: `.\restart_server.bat`
- ❌ Wrong: `restart_server.bat`

## Verify Server is Running

Once started, you should see:
```
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8003
```

## Test the Endpoint

- Health: http://localhost:8003/health
- API: http://localhost:8003/
- Generate docs: POST http://localhost:8003/generate-docs

## Troubleshooting

**404 Error:** Stop old server and restart
**Port in use:** Use `.\restart_server.bat` to stop and restart
**Python 3.14 error:** Always use `py -3.12` or Python 3.12 explicitly

