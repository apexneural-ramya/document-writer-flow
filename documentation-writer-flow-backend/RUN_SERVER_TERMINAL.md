# Run Server in Terminal - See CrewAI Status

## Quick Start

Run this command in your terminal:

```powershell
py -3.12 run_server.py
```

Or with full path:

```powershell
C:\Users\Dell\AppData\Local\Programs\Python\Python312\python.exe run_server.py
```

---

## What You'll See in Terminal

### Server Startup
```
🚀 Starting FastAPI server with extended timeouts for long-running CrewAI tasks...
📊 Timeout settings:
   - timeout_keep_alive: 1800 seconds (30 minutes)
   - timeout_graceful_shutdown: 1800 seconds (30 minutes)
   - Port: 8003 (auto-selected)
   - Host: 0.0.0.0

============================================================

INFO:     Started server process [PID]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8003
```

### When API Request Comes In
You'll see:
- FastAPI request logs
- Pipeline start/completion messages
- Performance logs from each step:
  - `[PERF] clone_repo: X.XXs`
  - `[PERF] preprocess_repo: X.XXs`
  - `[PERF] summarize_repo: X.XXs` ← **CrewAI LocalSummarizer running**
  - `[PERF] write_documentation: X.XXs` ← **CrewAI FinalDocWriter running**

### CrewAI Task Status

When the `summarize_repo` task runs (using LM Studio), you'll see:
- Repository cloning status
- Preprocessing output
- CrewAI agent execution logs
- Task completion or timeout messages

When the `write_documentation` task runs (using GPT-4o-mini), you'll see:
- Cloud LLM API calls
- Documentation generation progress
- File save confirmations

---

## Monitor CrewAI Status

### During Execution

Watch for these key indicators:

1. **Task Start**: `[Step 3] Summarizing repository with LocalSummarizer`
2. **Task Progress**: Performance logs showing elapsed time
3. **Task Completion**: `[PERF] summarize_repo: X.XXs`
4. **Timeout Warning**: If you see timeout errors, the task exceeded 120 seconds

### Performance Summary

At the end, you'll see:
```
# [PERFORMANCE SUMMARY]
# Total time: XX.XXs
#   - clone_repo: X.XXs
#   - preprocess_repo: X.XXs
#   - summarize_repo: X.XXs
#   - write_documentation: X.XXs
```

---

## Enable More Verbose Logging (Optional)

If you want to see detailed CrewAI logs, you can temporarily enable verbose mode:

1. Edit `crew_optimized.py`
2. Change `verbose=False` to `verbose=True` in both crew functions
3. Restart the server

**Note**: This will add more output but may slow down execution slightly.

---

## Stop Server

Press `Ctrl+C` in the terminal to stop the server gracefully.

---

## Troubleshooting

### No Output from CrewAI?
- Check that LM Studio is running
- Verify `.env` file has `OPENAI_API_KEY` set
- Check network connectivity for cloud LLM

### Timeout Errors?
- The task now has 120 seconds timeout (just fixed!)
- If it still times out, check LM Studio is responding

### Want More Details?
- Check `main.py` for request logging
- Check `documentation_flow_optimized.py` for step-by-step logs

---

## Example Terminal Output

```
🚀 Starting FastAPI server...
INFO:     Uvicorn running on http://0.0.0.0:8003

INFO:     127.0.0.1:XXXXX - "POST /generate-docs HTTP/1.1" 200 OK
# [Step 1] Cloning repository: https://github.com/user/repo
[PERF] clone_repo: 2.34s
# [Step 2] Preprocessing repository: /path/to/repo
[PERF] preprocess_repo: 0.45s
# [Step 3] Summarizing repository with LocalSummarizer
[PERF] summarize_repo: 15.67s  ← CrewAI task completed
# [Step 4] Writing documentation with FinalDocWriter
[PERF] write_documentation: 8.23s  ← CrewAI task completed

# [PERFORMANCE SUMMARY]
# Total time: 26.69s
```

