"""
Configuration for hybrid documentation generation workflow.
Supports LM Studio (local) and OpenAI (cloud) LLMs.
"""
import os
from pathlib import Path
from typing import Optional

# Load environment variables from .env file if it exists
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent / '.env'
    if env_path.exists():
        load_dotenv(env_path)
except ImportError:
    pass  # python-dotenv not installed, skip .env loading

# LM Studio Configuration
LM_STUDIO_BASE_URL = "http://localhost:1234/v1"
LM_STUDIO_API_KEY = "not-needed"  # LM Studio doesn't require API key
LM_STUDIO_MODEL = "deepseek-r1-distill-qwen-1.5b"  # Model name as it appears in LM Studio

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-4o-mini"  # Using gpt-4o-mini (GPT-4.1 mini may not be available yet)

# Embedding Configuration
EMBEDDING_MODEL = "nomic-embed-text"  # Can use LM Studio or OpenAI

# Server Configuration
MCP_SERVER_PORT = 8003
MCP_SERVER_URL = f"http://127.0.0.1:{MCP_SERVER_PORT}/sse"

# Workflow Configuration
WORKDIR = "workdir"
DOCS_DIR = "docs"

def get_local_llm_config():
    """Get configuration for local LLM (LM Studio)."""
    return {
        "base_url": LM_STUDIO_BASE_URL,
        "api_key": LM_STUDIO_API_KEY,
        "model": LM_STUDIO_MODEL,
        "temperature": 0.7,
    }

def get_cloud_llm_config():
    """Get configuration for cloud LLM (OpenAI)."""
    if not OPENAI_API_KEY:
        raise ValueError(
            "OPENAI_API_KEY environment variable is not set. "
            "Please set it with: export OPENAI_API_KEY='your-key'"
        )
    return {
        "model": OPENAI_MODEL,
        "api_key": OPENAI_API_KEY,
        "temperature": 0.3,  # Lower temperature for more consistent output
    }

def validate_config():
    """Validate that all required configuration is present."""
    errors = []
    
    # Check OpenAI API key if cloud LLM will be used
    if not OPENAI_API_KEY:
        errors.append("OPENAI_API_KEY environment variable is not set")
    
    return errors

