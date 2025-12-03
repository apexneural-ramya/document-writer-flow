# Python Version Fix

## Problem

The server is failing to start because it's using **Python 3.14**, which is incompatible with CrewAI/Pydantic V1.

**Error:**
```
pydantic.v1.errors.ConfigError: unable to infer type for attribute "tool_name"
UserWarning: Core Pydantic V1 functionality isn't compatible with Python 3.14 or greater.
```

## Solution

This project **requires Python 3.12** (as specified in `.python-version`).

### Option 1: Use Python 3.12 Explicitly (Recommended)

**Windows Command:**
```bash
C:\Users\Dell\AppData\Local\Programs\Python\Python312\python.exe run_server.py
```

**Or use the batch file:**
```bash
start_server.bat
```

### Option 2: Set Python 3.12 as Default

Make sure Python 3.12 is in your PATH before Python 3.14.

Check your PATH:
```bash
where python
```

If Python 3.14 comes first, you need to adjust your PATH or use Option 1.

### Option 3: Use Python Launcher (py)

```bash
py -3.12 run_server.py
```

## Verify Python Version

Before starting the server, verify you're using Python 3.12:

```bash
C:\Users\Dell\AppData\Local\Programs\Python\Python312\python.exe --version
```

Should output: `Python 3.12.x`

## Why Python 3.12?

- CrewAI uses Pydantic V1
- Pydantic V1 is incompatible with Python 3.14+
- Python 3.12 is the recommended version for this project

