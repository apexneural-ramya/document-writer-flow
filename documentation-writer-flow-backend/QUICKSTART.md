# Quick Start Guide

Get up and running in 5 minutes!

## Prerequisites Check

- [ ] Python 3.12+ installed
- [ ] LM Studio installed
- [ ] OpenAI API key obtained

## Step-by-Step Setup

### 1. Install LM Studio & Model (2 minutes)

1. Download: https://lmstudio.ai/
2. Install and launch LM Studio
3. Search for "DeepSeek-R1-1.5B" → Download
4. Load the model
5. Start Local Server (port 1234)

### 2. Set Environment Variable (30 seconds)

**PowerShell:**
```powershell
$env:OPENAI_API_KEY="sk-your-key-here"
```

**Command Prompt:**
```cmd
set OPENAI_API_KEY=sk-your-key-here
```

### 3. Install Dependencies (1 minute)

```bash
pip install -r requirements.txt
```

### 4. Configure Cursor MCP (1 minute)

1. Cursor Settings → MCP
2. Add server:
```json
{
    "mcpServers": {
        "doc-writer": {
            "url": "http://127.0.0.1:8003/sse"
        }
    }
}
```

### 5. Start Server (30 seconds)

```bash
python server.py
```

### 6. Connect in Cursor

- Go to MCP settings
- Toggle "doc-writer" connection
- Done! ✅

## Test It

In Cursor chat:
```
Generate documentation for https://github.com/your-username/your-repo
```

## Troubleshooting

**LM Studio not connecting?**
- Check Local Server is running
- Verify port 1234 is accessible
- Test: http://localhost:1234/v1/models

**OpenAI API error?**
- Verify API key is set: `echo $env:OPENAI_API_KEY`
- Check key is valid
- Ensure you have API credits

**Server won't start?**
- Check port 8003 is free
- Verify all dependencies installed
- Check Python version: `python --version`

## Next Steps

- Read full [README.md](README.md) for detailed documentation
- Customize agents in `agents_local.py` and `agents_cloud.py`
- Adjust configuration in `config.py`

