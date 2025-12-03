# Fix Server Startup Error

## Problem
Server fails with: `pydantic.v1.errors.ConfigError: unable to infer type for attribute "tool_name"`

**Cause:** Using Python 3.14, but project requires Python 3.12

## Solution: Use Python 3.12

### Option 1: Use Batch File (Easiest)

```bash
start_server.bat
```

### Option 2: Use Python 3.12 Directly

```bash
C:\Users\Dell\AppData\Local\Programs\Python\Python312\python.exe run_server.py
```

### Option 3: Use Python Launcher

```bash
py -3.12 run_server.py
```

## Verify It Works

After starting, you should see:
```
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8003
```

**NOT** the Pydantic error.

## Test the Endpoint

Once running, test:
- Health: http://localhost:8003/health
- Generate docs: POST http://localhost:8003/generate-docs

