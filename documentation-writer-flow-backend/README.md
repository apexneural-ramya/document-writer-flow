# Documentation Writer Flow - Hybrid Local/Cloud LLM Workflow

This project implements a hybrid documentation generation workflow using **LM Studio (local)** for analysis and planning, and **OpenAI GPT-4o-mini (cloud)** for final polished documentation writing.

## Architecture

### Hybrid LLM Approach

- **Local LLM (LM Studio)**: DeepSeek-R1-1.5B
  - Used for: Code analysis, embeddings, outline planning, quality checking
  - Runs locally, no API costs
  - Optimized for Windows 12GB RAM systems

- **Cloud LLM (OpenAI)**: GPT-4o-mini
  - Used for: Final documentation writing, polishing, complex reasoning
  - High-quality output for publication-ready docs

### Two Pipeline Options

The project supports two pipeline modes:

#### 1. **Full Pipeline** (5 Agents, 7 Steps) - Comprehensive Documentation

**Agents:**
1. **CodebaseAnalyzerAgent** (Local) - Analyzes codebase structure
2. **EmbeddingAgent** (Local) - Creates embeddings and semantic search
3. **PlannerAgent** (Local) - Plans documentation structure
4. **WriterAgent** (Cloud) - Writes polished final documentation
5. **QualityCheckAgent** (Local) - Reviews and validates documentation

**Workflow Steps:**
1. **Clone Repository** - Downloads the target repository
2. **Analyze Codebase** (Local LLM) - Analyzes structure and components
3. **Create Embeddings** (Local LLM) - Performs semantic search
4. **Plan Documentation** (Local LLM) - Creates documentation outline
5. **Write Documentation** (Cloud LLM) - Generates polished final docs
6. **Quality Check** (Local LLM) - Reviews and validates output
7. **Save Files** - Documentation saved to `docs/` folder

**Detailed Workflow:**

The full pipeline executes the following steps in sequence:

1. **Clone Repository** - Downloads the target repository
   - Handles GitHub URLs with branches and subdirectories
   - Creates isolated workspace for each request
   - Supports shallow clones for faster execution

2. **Analyze Codebase** (Local LLM) - Analyzes structure and components
   - Uses CodebaseAnalyzerAgent with LM Studio
   - Identifies project structure, key components, and architecture
   - Generates comprehensive codebase analysis
   - Output saved to `SUMMARY.md`

3. **Create Embeddings** (Local LLM) - Performs semantic search
   - Uses EmbeddingAgent with LM Studio
   - Creates semantic mappings of code components
   - Finds relevant documentation and examples
   - Output saved to `COMPONENTS.md`

4. **Plan Documentation** (Local LLM) - Creates documentation outline
   - Uses PlannerAgent with LM Studio
   - Creates structured documentation plan with sections
   - Defines overview, prerequisites, examples, and goals
   - Output saved to `STRUCTURE.md` and `plan.json`

5. **Write Documentation** (Cloud LLM) - Generates polished final docs
   - Uses WriterAgent with OpenAI GPT-4o-mini
   - Creates publication-ready documentation
   - Includes code examples, diagrams, and clear explanations
   - Output saved to `FINAL_DOCUMENTATION.md`

6. **Quality Check** (Local LLM) - Reviews and validates output
   - Uses QualityCheckAgent with LM Studio
   - Validates accuracy, completeness, and clarity
   - Checks formatting and consistency
   - Provides quality assurance report

7. **Save Files** - Documentation saved to `docs/` folder
   - Creates repo-specific folder: `docs/{repo-name}/`
   - Saves all generated files in organized structure
   - Returns combined markdown for API response

**Output Files** (saved in `docs/{repo-name}/`):
- `SUMMARY.md` - Codebase analysis summary
- `STRUCTURE.md` - Documentation structure/overview
- `COMPONENTS.md` - Component analysis from embeddings
- `FINAL_DOCUMENTATION.md` - Complete polished documentation
- `plan.json` - Full documentation plan (JSON)

#### 2. **Optimized Pipeline** (3 Agents, 5 Steps) - Fast Execution (10-20 seconds)

**Agents:**
1. **LocalRepoParserAgent** (Local) - Scans repo, detects important files
2. **LocalSummarizerAgent** (Local) - Summarizes files one-by-one
3. **CloudDocWriterAgent** (Cloud) - Generates final documentation

**Workflow Steps:**
1. `clone_repo` - Fast shallow clone (depth=1)
2. `preprocess_repo` - Python preprocessing (no LLM calls)
3. `parse_repo` - Parse repo structure (Local LLM)
4. `summarize_files` - Summarize important files (Local LLM)
5. `generate_docs` - Generate final documentation (Cloud LLM)

**Output Files** (saved in `docs/{repo-name}/`):
- `documentation.mdx` - Complete documentation

**Default Mode:** The FastAPI server uses the optimized pipeline by default for fast execution.

---

## Setup and Installation

### Prerequisites

- **Python 3.12+** (Python 3.14+ not supported due to Pydantic V1 compatibility)
- **LM Studio** installed and running
- **OpenAI API Key** (for cloud LLM)
- **Git** (for cloning repositories)
- **Windows 10/11** (12GB RAM recommended)

### Step 1: Install LM Studio

1. Download LM Studio from [https://lmstudio.ai/](https://lmstudio.ai/)
2. Install and launch LM Studio
3. Download **DeepSeek-R1-1.5B** model:
   - Go to "Search" tab
   - Search for "deepseek-r1-distill-qwen-1.5b" or "DeepSeek-R1-1.5B"
   - Download the model
4. Load the model in LM Studio
5. **Enable Local Server**:
   - Go to "Local Server" tab
   - Click "Start Server"
   - Ensure it's running on port **1234**
   - Verify API endpoint: `http://localhost:1234/v1`

### Step 2: Set OpenAI API Key

**Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY="your-api-key-here"
```

**Windows (Command Prompt):**
```cmd
set OPENAI_API_KEY=your-api-key-here
```

**Permanent (Windows):**
1. Open System Properties → Environment Variables
2. Add new User Variable:
   - Name: `OPENAI_API_KEY`
   - Value: `your-api-key-here`

**Or use .env file:**
Create a `.env` file in the project root:
```
OPENAI_API_KEY=your-api-key-here
```

### Step 3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or using `uv`:
```bash
uv sync
```

### Step 4: Configure Model Name (if needed)

Edit `config.py` and update `LM_STUDIO_MODEL` if your model name differs:
```python
LM_STUDIO_MODEL = "deepseek-r1-distill-qwen-1.5b"  # Update to match your LM Studio model name
```

---

## Running the Project

### Method 1: FastAPI Server (Recommended)

**Step 1: Start the Server**

```bash
# Using Python 3.12 explicitly (recommended)
py -3.12 run_server.py
```

Or use the batch script:
```bash
restart_server.bat
```

The server will:
- Auto-detect an available port (tries 8004, then 8003, then any free port)
- Start on `http://localhost:8004` (or the detected port)
- Use extended timeouts for long-running tasks

**Step 2: Check Server Status**

```bash
curl http://localhost:8004/health
```

**Step 3: Generate Documentation via API**

```bash
curl -X POST http://localhost:8004/generate-docs \
  -H "Content-Type: application/json" \
  -d "{\"repo_url\": \"https://github.com/user/repo.git\"}"
```

**Response:**
```json
{
  "documentation": "<combined markdown content>"
}
```

**API Endpoints:**
- `POST /generate-docs` - Generate documentation for a repository
- `GET /health` - Health check
- `GET /` - API information

**CORS Configuration:**
- Allowed origins: `http://localhost:3005`, `http://127.0.0.1:3005`

### Method 2: CLI Mode

```bash
python main.py
```

Enter a GitHub repository URL when prompted.

### Method 3: Via MCP Server (For Cursor IDE)

**Step 1: Start the MCP Server**

```bash
python server.py
```

**Step 2: Configure in Cursor IDE**

Add to Cursor MCP settings:
```json
{
    "mcpServers": {
        "doc-writer": {
            "url": "http://127.0.0.1:8003/sse"
        }
    }
}
```

---

## Documentation Storage

### Repository-Specific Folders

Each repository URL gets its own folder in `docs/`:

```
docs/
├── repo-name-1/
│   ├── SUMMARY.md
│   ├── STRUCTURE.md
│   ├── COMPONENTS.md
│   ├── FINAL_DOCUMENTATION.md
│   └── plan.json
├── repo-name-2/
│   └── documentation.mdx
└── compress-folder-files-to-Zip/
    └── documentation.mdx
```

**Folder Naming:**
- Repository name is extracted from GitHub URL
- Special characters are sanitized (replaced with `_`)
- Each URL gets an isolated folder

---

## Project Structure

```
documentation-writer-flow/
├── config.py                      # Configuration (LM Studio + OpenAI)
├── agents_local.py                # Local agents (LM Studio)
├── agents_cloud.py                # Cloud agents (OpenAI)
├── agents_optimized.py            # Optimized agents (3-agent mode)
├── tasks.py                       # Task definitions (full pipeline)
├── tasks_optimized.py             # Optimized task definitions
├── crew.py                        # Crew orchestration (full pipeline)
├── crew_optimized.py              # Optimized crew orchestration
├── documentation_flow.py          # Full workflow (5 agents, 7 steps)
├── documentation_flow_optimized.py # Optimized workflow (3 agents, 5 steps)
├── preprocessor.py                # Python preprocessing utilities
├── main.py                        # Entry point + FastAPI server
├── run_server.py                  # Server startup script
├── server.py                      # MCP server
├── utils.py                       # Utility functions
├── requirements.txt               # Dependencies
├── schemas/
│   └── models.py                  # Data models
├── docs/                          # Generated documentation (created at runtime)
│   └── {repo-name}/              # Repo-specific folders
└── workdir/                       # Temporary workspace (created at runtime)
```

---

## Configuration

### LM Studio Settings

- **Base URL**: `http://localhost:1234/v1`
- **Model**: `deepseek-r1-distill-qwen-1.5b` (configurable in `config.py`)
- **Temperature**: 0.7 (for local agents)

### OpenAI Settings

- **Model**: `gpt-4o-mini`
- **Temperature**: 0.3 (for consistent output)
- **API Key**: Set via `OPENAI_API_KEY` environment variable

### Server Settings

- **Default Port**: 8004 (auto-detects if unavailable)
- **Fallback Ports**: 8003, then any free port
- **Timeout**: 1800 seconds (30 minutes) for long-running tasks

---

## Troubleshooting

### LM Studio Connection Issues

**Error**: `LM Studio is not accessible`

**Solutions**:
1. Ensure LM Studio is running
2. Check Local Server is started (port 1234)
3. Verify model is loaded in LM Studio
4. Test connection: Open `http://localhost:1234/v1/models` in browser

### OpenAI API Issues

**Error**: `OPENAI_API_KEY environment variable is not set`

**Solutions**:
1. Set the environment variable (see Step 2 above)
2. Restart your terminal/IDE after setting
3. Verify with: `echo $env:OPENAI_API_KEY` (PowerShell)

### Model Name Mismatch

**Error**: Model not found in LM Studio

**Solutions**:
1. Check exact model name in LM Studio
2. Update `LM_STUDIO_MODEL` in `config.py` to match exactly
3. Ensure model is loaded in LM Studio
4. Model should be: `deepseek-r1-distill-qwen-1.5b`

### Port Already in Use

**Error**: Port 8004 (or 8003) already in use

**Solutions**:
1. Use `restart_server.bat` - it will auto-kill existing processes
2. Or manually kill the process:
   ```bash
   # Windows PowerShell
   Get-Process -Id (Get-NetTCPConnection -LocalPort 8004).OwningProcess | Stop-Process
   ```
3. Server will auto-detect next available port

### Python Version Issues

**Error**: `pydantic.v1.errors.ConfigError` (Python 3.14+)

**Solutions**:
1. Use Python 3.12 explicitly: `py -3.12 run_server.py`
2. Or use the batch script: `restart_server.bat` (uses Python 3.12)

### Git Clone Errors

**Error**: `fatal: could not create work tree dir: File exists`

**Solutions**:
1. This is handled automatically with retry logic
2. If persists, check workspace directory permissions
3. Clear temp workspace: `%TEMP%\workspaces\`

---

## Example Usage

### Via FastAPI

```bash
# Generate documentation
curl -X POST http://localhost:8004/generate-docs \
  -H "Content-Type: application/json" \
  -d "{\"repo_url\": \"https://github.com/user/repo.git\"}"

# Response:
{
  "documentation": "# Documentation\n\n..."
}
```

### Via Python

```python
from main import run_documentation_pipeline

# Full pipeline (5 agents, 7 steps)
markdown = run_documentation_pipeline(
    repo_url="https://github.com/user/repo.git",
    optimized=False  # Use full pipeline
)

# Optimized pipeline (3 agents, 5 steps) - default
markdown = run_documentation_pipeline(
    repo_url="https://github.com/user/repo.git",
    optimized=True  # Fast execution (10-20 seconds)
)
```

---

## Cost Optimization

- **Local tasks** (analysis, planning, quality check) use LM Studio - **$0 cost**
- **Cloud tasks** (final writing) use GPT-4o-mini - **Low cost** (~$0.15 per 1M tokens)
- Typical repository: ~$0.10-0.50 per documentation generation
- **Optimized pipeline** uses fewer LLM calls - even lower cost

---

## Performance

### Full Pipeline (5 Agents, 7 Steps)
- **Execution Time**: 5-15 minutes (depending on repo size)
- **Use Case**: Comprehensive, detailed documentation
- **Output**: Multiple files (SUMMARY, STRUCTURE, COMPONENTS, FINAL_DOCUMENTATION)

### Optimized Pipeline (3 Agents, 5 Steps)
- **Execution Time**: 10-20 seconds (small repositories)
- **Use Case**: Fast documentation generation
- **Output**: Single documentation file

---

## Features

- ✅ **Hybrid LLM Architecture**: Local + Cloud for optimal cost/performance
- ✅ **Two Pipeline Modes**: Full comprehensive or optimized fast execution
- ✅ **Repository-Specific Storage**: Each repo gets its own docs folder
- ✅ **FastAPI Server**: REST API for easy integration
- ✅ **Per-Request Workspace Isolation**: Safe concurrent requests
- ✅ **Error Recovery**: Handles partial clones and failures gracefully
- ✅ **CORS Support**: Frontend integration ready

---

## Requirements

- **RAM**: 12GB+ recommended (for LM Studio)
- **Storage**: ~2GB for LM Studio model
- **Internet**: Required for OpenAI API and cloning repos
- **OS**: Windows 10/11 (tested), Linux/Mac should work
- **Python**: 3.12+ (3.14+ not supported)

---

## Contributing

Contributions welcome! Please fork the repository and submit pull requests.

---

## License

[Add your license here]
