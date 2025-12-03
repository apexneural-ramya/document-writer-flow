# How to Start FastAPI Server

## Quick Start (Choose One Method)

### ✅ Method 1: Use Batch Script (Easiest)

**Double-click or run:**
```powershell
.\restart_server.bat
```

This script will:
- Stop any existing server on ports 8003/8004
- Start the server with Python 3.12
- Auto-select an available port (8003 or 8004)

---

### ✅ Method 2: Direct Python Command

```powershell
py -3.12 run_server.py
```

Or with full path:
```powershell
C:\Users\Dell\AppData\Local\Programs\Python\Python312\python.exe run_server.py
```

---

### ✅ Method 3: Use Main File (Alternative)

```powershell
py -3.12 main.py --server
```

---

## Server Details

Once started, the server will:
- 🚀 **Auto-select port**: 8003 (or 8004 if 8003 is busy)
- ⏱️ **Extended timeouts**: 30 minutes for long-running tasks
- 🌐 **API Endpoint**: `http://localhost:8003/generate-docs` (or 8004)
- ❤️ **Health Check**: `http://localhost:8003/health` (or 8004)

---

## Verify Server is Running

### Check in Browser:
- Health: http://localhost:8003/health
- API Info: http://localhost:8003/

### Check in Terminal:
```powershell
# Check port 8003
netstat -ano | findstr ":8003.*LISTENING"

# Check port 8004
netstat -ano | findstr ":8004.*LISTENING"
```

### Test the API:
```powershell
curl http://localhost:8003/health
```

---

## Server Features

- ✅ **Auto-port detection**: Tries 8003, falls back to 8004
- ✅ **Extended timeouts**: 1800 seconds (30 minutes) for CrewAI tasks
- ✅ **CORS enabled**: Allows requests from `http://localhost:3005`
- ✅ **Workspace isolation**: Each request gets its own workspace
- ✅ **Error handling**: Proper HTTP status codes and error messages

---

## Stop Server

### In Terminal:
Press `Ctrl+C` in the server terminal window

### Using Script:
```powershell
.\stop_server.bat
```

---

## Troubleshooting

### Port Already in Use?
Run `.\restart_server.bat` - it will automatically stop existing processes.

### Server Won't Start?
1. Make sure Python 3.12 is installed
2. Check if dependencies are installed: `pip install -r requirements.txt`
3. Verify LM Studio is running (for local LLM)
4. Check `.env` file has `OPENAI_API_KEY` set

### Need Different Port?
Edit `run_server.py` and change the port numbers in the `get_available_port()` function.

---

## Quick Reference

| Action | Command |
|--------|---------|
| Start Server | `.\restart_server.bat` |
| Check Status | `netstat -ano \| findstr ":8003.*LISTENING"` |
| Test Health | `curl http://localhost:8003/health` |
| Stop Server | `Ctrl+C` or `.\stop_server.bat` |

---

## API Endpoint Usage

Once server is running, you can test the API:

```bash
curl -X POST http://localhost:8003/generate-docs \
  -H "Content-Type: application/json" \
  -d '{"repo_url": "https://github.com/user/repo.git"}'
```

Or from your frontend at `http://localhost:3005`.

