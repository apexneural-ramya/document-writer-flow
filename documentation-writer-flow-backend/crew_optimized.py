"""
3-agent crew orchestration for stable, timeout-free documentation generation.
Agents: LocalRepoParserAgent + LocalSummarizerAgent + CloudDocWriterAgent
Tasks: parse_repo → summarize_files → generate_docs
"""
from crewai import Crew
from agents_optimized import (
    create_local_repo_parser_agent,
    create_local_summarizer_agent,
    create_cloud_doc_writer_agent
)
from tasks_optimized import (
    create_parse_repo_task,
    create_summarize_file_task,
    create_generate_docs_task
)
from typing import Dict, List

def create_parse_repo_crew(repo_context: str):
    """
    Crew for Task 1: Parse repository structure.
    Single agent: LocalRepoParserAgent
    """
    parser_agent = create_local_repo_parser_agent()
    parse_task = create_parse_repo_task(parser_agent, repo_context)
    
    return Crew(
        agents=[parser_agent],
        tasks=[parse_task],
        verbose=False,
        process="sequential",
    )

def create_summarize_files_crew(file_path: str, file_content: str):
    """
    Crew for Task 2: Summarize individual files.
    Single agent: LocalSummarizerAgent (will be called per-file)
    """
    summarizer_agent = create_local_summarizer_agent()
    summarize_task = create_summarize_file_task(summarizer_agent, file_path, file_content)
    
    return Crew(
        agents=[summarizer_agent],
        tasks=[summarize_task],
        verbose=False,
        process="sequential",
    )

def create_generate_docs_crew(repo_structure: Dict, file_summaries: List[Dict]):
    """
    Crew for Task 3: Generate final documentation.
    Single agent: CloudDocWriterAgent
    """
    writer_agent = create_cloud_doc_writer_agent()
    generate_task = create_generate_docs_task(writer_agent, repo_structure, file_summaries)
    
    return Crew(
        agents=[writer_agent],
        tasks=[generate_task],
        verbose=False,
        process="sequential",
    )

# Legacy functions for backward compatibility (deprecated)
def create_summary_crew(repo_context: str):
    """DEPRECATED: Use create_parse_repo_crew() instead."""
    return create_parse_repo_crew(repo_context)

def create_documentation_crew(repo_context: str, summary: str):
    """DEPRECATED: Use create_generate_docs_crew() instead."""
    # Fallback - create minimal crew structure
    from agents_optimized import create_cloud_doc_writer_agent
    from tasks_optimized import create_generate_docs_task
    
    writer_agent = create_cloud_doc_writer_agent()
    generate_task = create_generate_docs_task(
        writer_agent,
        {"structure": [], "important_files": []},
        [{"file": "unknown", "summary": summary}]
    )
    
    return Crew(
        agents=[writer_agent],
        tasks=[generate_task],
        verbose=False,
        process="sequential",
    )
