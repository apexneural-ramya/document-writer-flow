"""
3-task architecture for stable, timeout-free documentation generation.
Tasks: parse_repo → summarize_files → generate_docs
"""
from crewai import Task
from typing import List, Dict
import json

def truncate_text(text: str, max_chars: int = 1000) -> str:
    """Truncate text to limit input size for local LLM."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "... [truncated]"

def create_parse_repo_task(agent, repo_context: str) -> Task:
    """
    Task 1: parse_repo
    agent: LocalRepoParserAgent
    description: "Analyze repo structure & identify important files."
    output: repo_structure.json, important_files list
    max_execution_time: 40   # small prompt, safe
    max_retries: 0
    """
    # Truncate context for small token usage
    truncated_context = truncate_text(repo_context, max_chars=800)
    
    return Task(
        description=f"""
        Analyze this repository structure and identify important files.
        
        Repository Context:
        {truncated_context}
        
        Your task:
        1. Analyze the repository structure (directories, file organization)
        2. Identify important files (config files, main entry points, README, package files, etc.)
        3. Create a clean structured summary with:
           - Repository structure overview (main directories)
           - List of important files with their purposes
           - Primary language/framework detected
        
        Output format (JSON):
        {{
            "structure": ["dir1", "dir2", ...],
            "important_files": [
                {{"path": "file1.py", "purpose": "main entry point"}},
                {{"path": "config.py", "purpose": "configuration"}},
                ...
            ],
            "language": "python",
            "framework": "fastapi"
        }}
        
        Keep response brief - MAX 256 tokens total. Focus only on structure and important files.
        """,
        agent=agent,
        expected_output="JSON structure with repository structure, important_files list, language, and framework",
        max_execution_time=40,  # Small prompt, safe timeout
        max_retries=0  # No retries to avoid cascading timeouts
    )

def create_summarize_file_task(agent, file_path: str, file_content: str) -> Task:
    """
    Task 2: summarize_files (per-file version)
    agent: LocalSummarizerAgent
    description: "Summarize each important file individually."
    output: short 4-6 line summary
    max_execution_time: 40 per file
    max_retries: 0
    """
    # Truncate file content for per-file summarization
    truncated_content = truncate_text(file_content, max_chars=1500)
    
    return Task(
        description=f"""
        Analyze and summarize this single file.
        
        File Path: {file_path}
        
        File Content:
        {truncated_content}
        
        Create a concise 4-6 line summary covering:
        1. File purpose (what it does)
        2. Key functions/classes (main components)
        3. Important features or responsibilities
        
        Keep it brief - MAX 384 tokens. Focus only on this file, no external context needed.
        """,
        agent=agent,
        expected_output="Brief 4-6 line summary of the file's purpose and key components",
        max_execution_time=40,  # 40 seconds per file
        max_retries=0  # No retries
    )

def create_generate_docs_task(agent, repo_structure: Dict, file_summaries: List[Dict]) -> Task:
    """
    Task 3: generate_docs
    agent: CloudDocWriterAgent
    description: "Generate final documentation markdown."
    output: final_markdown.md
    max_execution_time: 120
    """
    # Format file summaries for context
    summaries_text = ""
    for summary in file_summaries[:10]:  # Limit to 10 files
        summaries_text += f"\n{summary.get('file', 'unknown')}:\n{summary.get('summary', '')}\n"
    
    # Truncate if too long
    summaries_text = truncate_text(summaries_text, max_chars=2000)
    
    return Task(
        description=f"""
        Generate comprehensive documentation for this repository based on the analysis.
        
        Repository Structure:
        {json.dumps(repo_structure, indent=2)}
        
        File Summaries:
        {summaries_text}
        
        Create complete documentation including:
        1. Project Overview - clear introduction and purpose
        2. Quick Start Guide - installation and basic usage
        3. Architecture Overview - key components and structure based on file summaries
        4. API/Usage Examples - how to use the main features (based on file analysis)
        5. Configuration - important settings and options
        
        Write clear, professional markdown documentation ready for publication.
        Be comprehensive but concise. Include code examples where helpful.
        Target length: 1000-2000 words.
        """,
        agent=agent,
        expected_output="Complete markdown documentation covering overview, quick start, architecture, usage examples, and configuration",
        max_execution_time=120  # 120 seconds for final documentation
    )

# Legacy functions for backward compatibility (deprecated)
def create_summarize_repo_task(agent, repo_context: str) -> Task:
    """DEPRECATED: Use create_parse_repo_task() instead."""
    return create_parse_repo_task(agent, repo_context)

def create_write_documentation_task(agent, repo_context: str, summary: str) -> Task:
    """DEPRECATED: Use create_generate_docs_task() instead."""
    # Fallback implementation
    return Task(
        description=f"Generate documentation from context and summary.",
        agent=agent,
        expected_output="Complete markdown documentation"
    )
