# 🚀 How to Run This Project

Complete step-by-step guide to get your documentation generator running.

---

## 📋 Prerequisites Checklist

Before starting, ensure you have:

- [ ] **Python 3.12** installed (required for CrewAI compatibility)
- [ ] **LM Studio** installed and running
- [ ] **OpenAI API Key** (for cloud LLM)
- [ ] **Git** installed (for cloning repositories)
- [ ] **Windows 10/11** with 12GB+ RAM recommended

---

## 🔧 Step 1: Install Python 3.12

**Check if Python 3.12 is installed:**
```powershell
py -3.12 --version
```

**If not installed:**
1. Download Python 3.12 from [python.org](https://www.python.org/downloads/)
2. Install it (check "Add Python to PATH" during installation)
3. Verify: `py -3.12 --version`

---

## 🔧 Step 2: Setup LM Studio

### Install LM Studio
1. Download from [https://lmstudio.ai/](https://lmstudio.ai/)
2. Install and launch LM Studio

### Download and Load Model
1. Open LM Studio
2. Go to **"Search"** tab
3. Search for **"DeepSeek-R1-1.5B"** or **"deepseek-r1-distill-qwen-1.5b"**
4. Download the model

### Start LM Studio Server
1. Go to **"Local Server"** tab in LM Studio
2. Click **"Start Server"**
3. Ensure it's running on port **1234**
4. Verify API endpoint: `http://localhost:1234/v1`

**⚠️ Keep LM Studio running while using the project!**

---

## 🔧 Step 3: Setup OpenAI API Key

### Option A: Using .env File (Recommended)
1. Open or create `.env` file in project root
2. Add this line:
```env
OPENAI_API_KEY=your-api-key-here
```

### Option B: Environment Variable (Windows PowerShell)
```powershell
$env:OPENAI_API_KEY="your-api-key-here"
```

### Option C: System Environment Variable (Permanent)
1. Open **System Properties** → **Environment Variables**
2. Add new **User Variable**:
   - Name: `OPENAI_API_KEY`
   - Value: `your-api-key-here`

---

## 🔧 Step 4: Install Python Dependencies

Open PowerShell in the project directory and run:

```powershell
py -3.12 -m pip install -r requirements.txt
```

**Or if you have Python 3.12 as default:**
```powershell
pip install -r requirements.txt
```

**Verify installation:**
```powershell
py -3.12 -c "import fastapi, uvicorn, crewai; print('All dependencies installed!')"
```

---

## 🔧 Step 5: Verify Configuration

### Check .env File
Your `.env` file should contain:
```env
OPENAI_API_KEY=your-api-key-here
```

### Verify LM Studio Model Name
Open `config.py` and check line 21:
```python
LM_STUDIO_MODEL = "deepseek-r1-distill-qwen-1.5b"
```

This should match the model name in LM Studio. If different, update it.

---

## 🚀 Step 6: Start the Server

### Method 1: Using Restart Script (Recommended)

**PowerShell:**
```powershell
.\restart_server.bat
```

This will:
- Stop any existing server on ports 8003/8004
- Start the server with Python 3.12
- Auto-select available port (8003 or 8004)

### Method 2: Direct Python Command

**PowerShell:**
```powershell
py -3.12 run_server.py
```

**Or with full path:**
```powershell
C:\Users\Dell\AppData\Local\Programs\Python\Python312\python.exe run_server.py
```

### Method 3: Using main.py

```powershell
py -3.12 main.py --server
```

---

## ✅ Step 7: Verify Server is Running

### Check Server Status

**Option A: Check Ports**
```powershell
netstat -ano | findstr ":8003.*LISTENING"
netstat -ano | findstr ":8004.*LISTENING"
```

**Option B: Test Health Endpoint**

**PowerShell:**
```powershell
Invoke-WebRequest -Uri "http://localhost:8003/health"
```

**Browser:**
- Open: http://localhost:8003/health
- Should see: `{"status":"ok","service":"documentation-generator"}`

**Option C: Test API Info**
- Open: http://localhost:8003/
- Should see API information

---

## 🎯 Step 8: Using the API

### Generate Documentation

**PowerShell:**
```powershell
$body = @{
    repo_url = "https://github.com/user/repo.git"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8003/generate-docs" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

**cURL:**
```bash
curl -X POST http://localhost:8003/generate-docs \
  -H "Content-Type: application/json" \
  -d '{"repo_url": "https://github.com/user/repo.git"}'
```

**Frontend:**
Point your frontend to:
```
POST http://localhost:8003/generate-docs
```

Request body:
```json
{
  "repo_url": "https://github.com/user/repo.git"
}
```

---

## 📝 Using CLI Mode (Alternative)

Instead of the API server, you can run documentation generation directly:

```powershell
py -3.12 main.py
```

Then enter the repository URL when prompted.

---

## 🛑 Stop the Server

**Option 1:** Press `Ctrl+C` in the server terminal window

**Option 2:** Use stop script
```powershell
.\stop_server.bat
```

**Option 3:** Kill process manually
```powershell
# Find process on port 8003
netstat -ano | findstr ":8003.*LISTENING"

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F
```

---

## 🔄 Restart the Server

```powershell
.\restart_server.bat
```

This stops the old server and starts a new one.

---

## ⚠️ Troubleshooting

### Server Not Starting

**Problem:** Port 8003 is already in use
**Solution:** Server will auto-switch to port 8004. Or manually stop the process:
```powershell
.\stop_server.bat
```

**Problem:** Python 3.14 error (Pydantic compatibility)
**Solution:** Always use Python 3.12:
```powershell
py -3.12 run_server.py
```

**Problem:** Unicode encoding error
**Solution:** Server script is already fixed. If persists, set:
```powershell
$env:PYTHONIOENCODING='utf-8'
```

### LM Studio Connection Issues

**Problem:** "LM Studio is not accessible"
**Solution:**
1. Ensure LM Studio is running
2. Check Local Server is started (port 1234)
3. Verify: http://localhost:1234/v1/models
4. Check model is loaded in LM Studio

### Missing Dependencies

**Problem:** `ModuleNotFoundError`
**Solution:**
```powershell
py -3.12 -m pip install -r requirements.txt
```

### OpenAI API Key Issues

**Problem:** "OpenAI API key not found"
**Solution:**
1. Check `.env` file has `OPENAI_API_KEY=your-key`
2. Or set environment variable:
   ```powershell
   $env:OPENAI_API_KEY="your-key"
   ```

### Frontend Can't Connect

**Problem:** 404 or CORS error
**Solution:**
1. Verify server is running: http://localhost:8003/health
2. Check frontend uses correct port (8003 or 8004)
3. Server has CORS enabled for localhost:3005

---

## 📊 Server Configuration

### Default Settings

- **Port:** 8003 (auto-falls back to 8004)
- **Host:** 0.0.0.0 (accessible from all interfaces)
- **Timeout:** 30 minutes (1800 seconds)
- **CORS:** Enabled for localhost:3005

### Port Selection

The server automatically:
1. Tries port **8003** first
2. Falls back to port **8004** if 8003 is busy
3. Displays which port was selected on startup

**If port 8004 is used, update frontend URL to:**
```
http://localhost:8004/generate-docs
```

---

## 🎯 Quick Reference

### Start Server
```powershell
.\restart_server.bat
```

### Check Status
```powershell
Invoke-WebRequest -Uri "http://localhost:8003/health"
```

### Stop Server
Press `Ctrl+C` or run `.\stop_server.bat`

### Test API
```powershell
Invoke-WebRequest -Uri "http://localhost:8003/" -Method GET
```

---

## 📚 Additional Resources

- **README.md** - Full project documentation
- **SERVER_STATUS.md** - Current server status
- **QUICK_START.md** - Quick start guide
- **START_SERVER_SIMPLE.md** - Simple server start guide

---

## ✅ Success Checklist

Before generating documentation, verify:

- [ ] ✅ Python 3.12 installed
- [ ] ✅ All dependencies installed
- [ ] ✅ LM Studio running with model loaded
- [ ] ✅ LM Studio server started on port 1234
- [ ] ✅ OpenAI API key configured in .env
- [ ] ✅ Server running on port 8003 or 8004
- [ ] ✅ Health check returns `{"status":"ok"}`
- [ ] ✅ Frontend configured with correct port

**Once all checked, you're ready to generate documentation! 🎉**

