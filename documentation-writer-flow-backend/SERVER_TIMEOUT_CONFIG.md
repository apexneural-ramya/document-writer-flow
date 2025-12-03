# Server Timeout Configuration

This document explains how to run the FastAPI server with extended timeouts for long-running CrewAI tasks.

## Timeout Settings

The server is configured with extended timeouts to handle long-running documentation generation tasks:

- **timeout_keep_alive**: 1800 seconds (30 minutes) - Keeps HTTP connections alive for long requests
- **timeout_graceful_shutdown**: 1800 seconds (30 minutes) - Waits for tasks to complete during shutdown

## Running the Server

### Option 1: Using run_server.py (Recommended)

```bash
python run_server.py
```

This script automatically configures all timeout settings.

### Option 2: Using main.py with --server flag

```bash
python main.py --server
```

This starts the server with the extended timeout settings.

### Option 3: Using uvicorn command line (Advanced)

If you need to run uvicorn directly from command line:

```bash
uvicorn main:app --host 0.0.0.0 --port 8003 --timeout-keep-alive 1800
```

Note: `timeout_graceful_shutdown` must be configured via Config object, so Option 1 or 2 is recommended.

### Option 4: CLI Mode (Original functionality)

For CLI mode without server:

```bash
python main.py
```

## Why Extended Timeouts?

Documentation generation using CrewAI can take 5-15 minutes (or longer for large repositories) because it involves:

1. Cloning the repository
2. Analyzing the codebase (Local LLM)
3. Creating embeddings (Local LLM)
4. Planning documentation (Local LLM)
5. Writing documentation (Cloud LLM)
6. Quality checks (Local LLM)

Without extended timeouts, the server may close connections or timeout requests before the task completes.

## Frontend Configuration

Your frontend should also have an extended timeout (at least 15-20 minutes) when calling the `/generate-docs` endpoint.

