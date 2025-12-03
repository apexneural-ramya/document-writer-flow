import re
import os
import stat
import yaml
import json
import urllib.request
import urllib.error
from crewai import LLM
from crewai.tasks import TaskOutput

# Load YAML configurations
def load_yaml_config(path):
    with open(path, 'r') as f:
        return yaml.safe_load(f)

def check_ollama_connection(base_url: str = "http://localhost:11434", timeout: int = 5) -> bool:
    """
    Check if Ollama is running and accessible.
    
    Args:
        base_url: Ollama server URL
        timeout: Connection timeout in seconds
    
    Returns:
        bool: True if Ollama is accessible, False otherwise
    """
    try:
        req = urllib.request.Request(f"{base_url}/api/tags")
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return response.status == 200
    except (urllib.error.URLError, OSError, TimeoutError):
        return False

def check_model_available(model_name: str, base_url: str = "http://localhost:11434") -> bool:
    """
    Check if a specific model is available in Ollama.
    
    Args:
        model_name: Name of the model (e.g., 'deepseek-r1:7b')
        base_url: Ollama server URL
    
    Returns:
        bool: True if model is available, False otherwise
    """
    try:
        req = urllib.request.Request(f"{base_url}/api/tags")
        with urllib.request.urlopen(req, timeout=5) as response:
            if response.status == 200:
                data = json.loads(response.read().decode())
                models = [model.get('name', '') for model in data.get('models', [])]
                return any(model_name in model for model in models)
        return False
    except Exception:
        return False

# Initialize LLM
def load_llm(model: str = "ollama/deepseek-r1:7b", base_url: str = "http://localhost:11434", validate: bool = True):
    """
    Initialize LLM with optional validation.
    
    Args:
        model: Model identifier (format: 'ollama/model-name')
        base_url: Ollama server URL
        validate: Whether to validate Ollama connection and model availability
    
    Returns:
        LLM: Configured LLM instance
    
    Raises:
        ConnectionError: If Ollama is not accessible
        ValueError: If model is not available
    """
    if validate:
        if not check_ollama_connection(base_url):
            raise ConnectionError(
                f"Ollama is not accessible at {base_url}. "
                "Please ensure Ollama is running. Start it with: ollama serve"
            )
        
        # Extract model name from 'ollama/model-name' format
        model_name = model.replace("ollama/", "")
        if not check_model_available(model_name, base_url):
            raise ValueError(
                f"Model '{model_name}' is not available in Ollama. "
                f"Please pull it first with: ollama pull {model_name}"
            )
    
    llm = LLM(
        model=model,
        base_url=base_url
    )
    return llm

# Check for mermaid syntax
def check_mermaid_syntax(task_output: TaskOutput):
    text = task_output.raw
    mermaid_blocks = re.findall(r'```mermaid\n(.*?)\n```', text, re.DOTALL)
    # Find all mermaid code blocks in the text
    for block in mermaid_blocks:
        diagram_text = block.strip()
        lines = diagram_text.split('\n')
        corrected_lines = []
        for line in lines:
            corrected_line = re.sub(r'\|.*?\|>', lambda match: match.group(0).replace('|>', '|'), line)
            corrected_lines.append(corrected_line)
        text = text.replace(block, "\n".join(corrected_lines))
    task_output.raw = text
    return (True, task_output)

# Force remove readonly files (for .git files)
def remove_readonly(func, path, _):
    os.chmod(path, stat.S_IWRITE)
    func(path)