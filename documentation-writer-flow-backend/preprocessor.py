"""
Fast Python preprocessing for repository scanning and file detection.
Optimized for speed - no LLM calls, pure Python processing.
"""
import os
from pathlib import Path
from typing import Dict, List, Tuple
import re

# Important file patterns
IMPORTANT_FILES = [
    "README.md", "readme.md", "README.txt", "readme.txt",
    "requirements.txt", "package.json", "setup.py", "pyproject.toml",
    "main.py", "app.py", "index.py", "__main__.py",
    "config.py", "settings.py", ".env.example", "dockerfile", "docker-compose.yml"
]

# Code file extensions (priority order)
CODE_EXTENSIONS = ['.py', '.js', '.ts', '.java', '.cpp', '.c', '.go', '.rs', '.rb', '.php']

# Directories to ignore
IGNORE_DIRS = {
    '.git', '__pycache__', 'node_modules', '.venv', 'venv', 'env',
    'dist', 'build', '.pytest_cache', '.mypy_cache', '.idea', '.vscode',
    'docs', 'test', 'tests', '__tests__'
}

def scan_repository(repo_path: Path, max_files: int = 20) -> Dict:
    """
    Fast repository scan - detects important files and structure.
    Returns essential metadata for LLM processing.
    """
    repo_info = {
        'structure': [],
        'important_files': [],
        'code_files': [],
        'file_count': 0,
        'language': 'unknown'
    }
    
    if not repo_path.exists():
        return repo_info
    
    # Quick scan with limited depth
    scanned = set()
    
    def should_ignore(path: Path) -> bool:
        """Check if path should be ignored."""
        parts = path.parts
        return any(ignore in parts for ignore in IGNORE_DIRS)
    
    # Scan for important files first
    for file_path in repo_path.rglob('*'):
        if file_path.is_file() and not should_ignore(file_path):
            file_name = file_path.name.lower()
            
            # Check for important files
            if file_name in [f.lower() for f in IMPORTANT_FILES]:
                rel_path = file_path.relative_to(repo_path)
                repo_info['important_files'].append({
                    'path': str(rel_path),
                    'name': file_path.name,
                    'size': file_path.stat().st_size
                })
            
            # Collect code files (limit to prevent overload)
            if file_path.suffix in CODE_EXTENSIONS and len(repo_info['code_files']) < max_files:
                rel_path = file_path.relative_to(repo_path)
                if str(rel_path) not in scanned:
                    repo_info['code_files'].append({
                        'path': str(rel_path),
                        'ext': file_path.suffix,
                        'size': file_path.stat().st_size
                    })
                    scanned.add(str(rel_path))
            
            repo_info['file_count'] += 1
    
    # Detect primary language
    ext_counts = {}
    for code_file in repo_info['code_files']:
        ext = code_file['ext']
        ext_counts[ext] = ext_counts.get(ext, 0) + 1
    
    if ext_counts:
        repo_info['language'] = max(ext_counts.items(), key=lambda x: x[1])[0]
    
    # Build simple structure
    top_level = []
    for item in repo_path.iterdir():
        if item.is_dir() and not should_ignore(item):
            top_level.append(item.name)
        elif item.is_file() and item.suffix in CODE_EXTENSIONS:
            top_level.append(item.name)
    
    repo_info['structure'] = sorted(top_level)[:10]  # Top 10 items
    
    return repo_info

def extract_file_summaries(repo_path: Path, file_paths: List[str], max_chars: int = 200) -> Dict[str, str]:
    """
    Extract brief summaries from important files.
    Returns file path -> summary mapping.
    """
    summaries = {}
    
    for file_path_str in file_paths[:10]:  # Limit to 10 files
        file_path = repo_path / file_path_str
        if not file_path.exists() or not file_path.is_file():
            continue
        
        try:
            content = file_path.read_text(encoding='utf-8', errors='ignore')
            
            # Extract first few lines (usually contains key info)
            lines = content.split('\n')[:10]
            summary = '\n'.join(lines)
            
            # Truncate if too long
            if len(summary) > max_chars:
                summary = summary[:max_chars] + "..."
            
            summaries[file_path_str] = summary
            
        except Exception:
            continue
    
    return summaries

def generate_context_summary(repo_info: Dict) -> str:
    """
    Generate a concise context summary for LLM.
    Pure Python - no LLM calls.
    """
    lines = []
    
    lines.append(f"Repository Structure:")
    lines.append(f"- Total files: {repo_info['file_count']}")
    lines.append(f"- Primary language: {repo_info['language']}")
    
    if repo_info['structure']:
        lines.append(f"- Top-level items: {', '.join(repo_info['structure'][:5])}")
    
    if repo_info['important_files']:
        lines.append(f"\nImportant files ({len(repo_info['important_files'])}):")
        for f in repo_info['important_files'][:5]:
            lines.append(f"  - {f['path']}")
    
    if repo_info['code_files']:
        lines.append(f"\nKey code files ({len(repo_info['code_files'])}):")
        for f in repo_info['code_files'][:5]:
            lines.append(f"  - {f['path']}")
    
    return '\n'.join(lines)

