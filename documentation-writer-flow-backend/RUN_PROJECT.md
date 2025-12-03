# 🚀 How to Run This Project - Complete Guide

## 📖 Table of Contents

1. [Quick Start (5 minutes)](#quick-start)
2. [Detailed Setup](#detailed-setup)
3. [Three Ways to Run](#three-ways-to-run)
4. [Current Server Status](#current-server-status)
5. [Troubleshooting](#troubleshooting)

---

## ⚡ Quick Start

### Prerequisites Check
- [ ] Python 3.12 installed
- [ ] LM Studio installed and running
- [ ] OpenAI API key ready

### One-Command Setup

```powershell
# Install dependencies
py -3.12 -m pip install -r requirements.txt

# Start server
.\restart_server.bat
```

### Verify Server
```powershell
# Test health endpoint
Invoke-WebRequest -Uri "http://localhost:8003/health"
```

---

## 📋 Detailed Setup

### Step 1: Python 3.12
```powershell
# Check version
py -3.12 --version
```

### Step 2: Install Dependencies
```powershell
py -3.12 -m pip install -r requirements.txt
```

### Step 3: Configure Environment
Create `.env` file:
```env
OPENAI_API_KEY=your-api-key-here
```

### Step 4: Setup LM Studio
1. Launch LM Studio
2. Download **DeepSeek-R1-1.5B** model
3. Load the model
4. Go to **Local Server** tab
5. Click **Start Server** (port 1234)
6. ✅ Keep it running!

### Step 5: Start Server
```powershell
.\restart_server.bat
```

---

## 🎯 Three Ways to Run

### 1️⃣ FastAPI Server (Recommended for Frontend)

**Start:**
```powershell
.\restart_server.bat
```

**Or:**
```powershell
py -3.12 run_server.py
```

**API Endpoint:**
```
POST http://localhost:8003/generate-docs
```

**Request Body:**
```json
{
  "repo_url": "https://github.com/user/repo.git"
}
```

**Response:**
```json
{
  "documentation": "# Generated Documentation\n\n..."
}
```

---

### 2️⃣ CLI Mode (Interactive)

**Start:**
```powershell
py -3.12 main.py
```

**Usage:**
1. Enter repository URL when prompted
2. Wait for generation
3. Check `docs/` folder for output

---

### 3️⃣ MCP Server (For Cursor IDE)

**Start:**
```powershell
py -3.12 server.py
```

**Configure in Cursor:**
```json
{
  "mcpServers": {
    "doc-writer": {
      "url": "http://127.0.0.1:8003/sse"
    }
  }
}
```

**Use in Cursor Chat:**
- `write_documentation("https://github.com/user/repo.git")`
- `list_docs()`
- `view_content("docs/file.mdx")`

---

## 📊 Current Server Status

**✅ Server is currently RUNNING on port 8003**

**Available Endpoints:**
- Health: http://localhost:8003/health
- API Info: http://localhost:8003/
- Generate Docs: POST http://localhost:8003/generate-docs

**To check status:**
```powershell
netstat -ano | findstr ":8003.*LISTENING"
Invoke-WebRequest -Uri "http://localhost:8003/health"
```

---

## 🛑 Stop Server

**Option 1:** Press `Ctrl+C` in server terminal

**Option 2:** Use stop script
```powershell
.\stop_server.bat
```

**Option 3:** Kill process
```powershell
# Find PID
netstat -ano | findstr ":8003.*LISTENING"
# Kill (replace <PID>)
taskkill /PID <PID> /F
```

---

## 🔄 Restart Server

```powershell
.\restart_server.bat
```

This will:
1. Stop any process on ports 8003/8004
2. Start new server with Python 3.12
3. Auto-select available port (8003 → 8004)

---

## ⚠️ Troubleshooting

### Port Already in Use
**Problem:** Port 8003 is busy
**Solution:** Server auto-switches to 8004. Or manually stop:
```powershell
.\stop_server.bat
```

### Python Version Error
**Problem:** Python 3.14 incompatibility
**Solution:** Always use Python 3.12:
```powershell
py -3.12 run_server.py
```

### LM Studio Not Accessible
**Problem:** "LM Studio is not accessible"
**Solution:**
1. Check LM Studio is running
2. Verify Local Server is started
3. Check port 1234: http://localhost:1234/v1/models
4. Ensure model is loaded

### Missing Dependencies
**Problem:** `ModuleNotFoundError`
**Solution:**
```powershell
py -3.12 -m pip install -r requirements.txt
```

### OpenAI API Key Missing
**Problem:** "OpenAI API key not found"
**Solution:**
1. Create `.env` file in project root
2. Add: `OPENAI_API_KEY=your-key-here`
3. Or set environment variable:
   ```powershell
   $env:OPENAI_API_KEY="your-key"
   ```

### Unicode Encoding Error
**Problem:** Emoji/encoding errors on Windows
**Solution:** Already fixed in code. If persists:
```powershell
$env:PYTHONIOENCODING='utf-8'
```

### Frontend Can't Connect
**Problem:** 404 or CORS error
**Solution:**
1. Verify server running: http://localhost:8003/health
2. Check correct port (8003 or 8004)
3. Server has CORS for localhost:3005

---

## 📚 Documentation Files

| File | Description |
|------|-------------|
| `HOW_TO_RUN.md` | Complete step-by-step guide |
| `QUICK_START_GUIDE.md` | 5-minute quick start |
| `RUN_PROJECT.md` | This file - overview |
| `README.md` | Full project documentation |
| `SERVER_STATUS.md` | Current server status |

---

## ✅ Pre-Flight Checklist

Before generating documentation:

- [ ] ✅ Python 3.12 installed and working
- [ ] ✅ All dependencies installed (`pip install -r requirements.txt`)
- [ ] ✅ LM Studio running with model loaded
- [ ] ✅ LM Studio Local Server started (port 1234)
- [ ] ✅ OpenAI API key configured (`.env` file)
- [ ] ✅ Server running (check port 8003/8004)
- [ ] ✅ Health check works (http://localhost:8003/health)
- [ ] ✅ Frontend configured with correct port

**All checked? You're ready to generate documentation! 🎉**

---

## 🎯 Quick Command Reference

```powershell
# Install dependencies
py -3.12 -m pip install -r requirements.txt

# Start server
.\restart_server.bat

# Check status
Invoke-WebRequest -Uri "http://localhost:8003/health"

# Stop server
.\stop_server.bat

# Test API
$body = @{repo_url="https://github.com/user/repo.git"} | ConvertTo-Json
Invoke-RestMethod -Uri "http://localhost:8003/generate-docs" -Method POST -ContentType "application/json" -Body $body
```

---

## 📞 Need Help?

1. Check `HOW_TO_RUN.md` for detailed instructions
2. Review `README.md` for full documentation
3. Check troubleshooting section above
4. Verify all prerequisites are met

**Happy documenting! 📝**

