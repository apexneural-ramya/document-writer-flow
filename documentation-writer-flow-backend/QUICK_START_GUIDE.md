# ⚡ Quick Start Guide

Get your documentation generator running in 5 minutes!

---

## 🎯 TL;DR - Fastest Way

```powershell
# 1. Install dependencies
py -3.12 -m pip install -r requirements.txt

# 2. Ensure LM Studio is running with model loaded
# 3. Ensure OpenAI API key is in .env file

# 4. Start server
.\restart_server.bat

# 5. Test it
Invoke-WebRequest -Uri "http://localhost:8003/health"
```

---

## 📝 Detailed Steps

### 1️⃣ Install Dependencies
```powershell
py -3.12 -m pip install -r requirements.txt
```

### 2️⃣ Configure Environment

**Create/edit `.env` file:**
```env
OPENAI_API_KEY=your-api-key-here
```

### 3️⃣ Start LM Studio
- Launch LM Studio
- Load **DeepSeek-R1-1.5B** model
- Go to **Local Server** tab
- Click **Start Server** (port 1234)
- ✅ Keep it running!

### 4️⃣ Start Backend Server
```powershell
.\restart_server.bat
```

**Wait for:**
```
INFO:     Uvicorn running on http://0.0.0.0:8003
```

### 5️⃣ Verify It Works

**Health Check:**
```powershell
Invoke-WebRequest -Uri "http://localhost:8003/health"
```

**Should return:**
```json
{"status":"ok","service":"documentation-generator"}
```

### 6️⃣ Use the API

**Test in PowerShell:**
```powershell
$body = @{
    repo_url = "https://github.com/user/repo.git"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8003/generate-docs" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

**Or point your frontend to:**
```
POST http://localhost:8003/generate-docs
```

---

## ⚠️ Common Issues

| Problem | Solution |
|---------|----------|
| Port 8003 in use | Server auto-switches to 8004 |
| Python 3.14 error | Use `py -3.12` explicitly |
| LM Studio not accessible | Start Local Server in LM Studio |
| Missing dependencies | Run `pip install -r requirements.txt` |
| OpenAI key not found | Add to `.env` file |

---

## 🔗 Quick Links

- **Full Guide:** See `HOW_TO_RUN.md`
- **Server Status:** See `SERVER_STATUS.md`
- **Troubleshooting:** See `HOW_TO_RUN.md` → Troubleshooting section

---

## ✅ Pre-Flight Checklist

Before generating docs, verify:

- [ ] Python 3.12 installed
- [ ] Dependencies installed
- [ ] LM Studio running (port 1234)
- [ ] OpenAI key in `.env`
- [ ] Server running (check port 8003/8004)
- [ ] Health check works

**All checked? You're ready! 🚀**

