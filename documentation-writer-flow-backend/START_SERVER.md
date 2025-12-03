# How to Start the API Server

## Quick Start

### Option 1: Using run_server.py (Recommended)

```bash
python run_server.py
```

This will start the server on port 8003 with extended timeouts.

### Option 2: Using main.py with --server flag

```bash
python main.py --server
```

### Option 3: Using uvicorn directly

```bash
uvicorn main:app --host 0.0.0.0 --port 8003
```

## What You'll See

When the server starts successfully, you'll see:

```
🚀 Starting FastAPI server with extended timeouts for long-running CrewAI tasks...
📊 Timeout settings:
   - timeout_keep_alive: 1800 seconds (30 minutes)
   - timeout_graceful_shutdown: 1800 seconds (30 minutes)
   - Port: 8003
   - Host: 0.0.0.0

INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8003
```

## Verify Server is Running

Open in browser or use curl:
- Health check: http://localhost:8003/health
- API info: http://localhost:8003/

## Test the API

```bash
curl -X POST http://localhost:8003/generate-docs \
  -H "Content-Type: application/json" \
  -d '{"repo_url": "https://github.com/user/repo"}'
```

## Prerequisites

Before starting the server, ensure:
1. ✅ LM Studio is running (port 1234)
2. ✅ OpenAI API key is set in `.env` file
3. ✅ All dependencies installed: `pip install -r requirements.txt`

## Stop the Server

Press `Ctrl+C` in the terminal where the server is running.

