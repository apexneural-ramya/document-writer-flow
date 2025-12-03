"""
3-agent architecture for stable, timeout-free documentation generation.
Agents: LocalRepoParserAgent (LM Studio) + LocalSummarizerAgent (LM Studio) + CloudDocWriterAgent (GPT-4o-mini)
"""
from crewai import Agent, LLM
from crewai_tools import DirectoryReadTool, FileReadTool
from config import get_local_llm_config, get_cloud_llm_config
from langchain_openai import ChatOpenAI

def get_local_llm_optimized():
    """Initialize optimized local LLM with token limits."""
    config = get_local_llm_config()
    
    # Use CrewAI LLM class - model name should match config format
    # Check if model already has openai/ prefix
    model_name = config['model']
    if not model_name.startswith('openai/'):
        model_name = f"openai/{model_name}"
    
    llm = LLM(
        model=model_name,
        base_url=config["base_url"],
        api_key=config["api_key"],
        temperature=0.3,  # Lower temperature for faster, more focused responses
    )
    
    return llm

def get_cloud_llm_optimized():
    """Initialize optimized cloud LLM for final documentation."""
    config = get_cloud_llm_config()
    
    return ChatOpenAI(
        model=config["model"],
        api_key=config["api_key"],
        temperature=0.3,  # Lower temperature for consistent output
        max_tokens=2048,  # Increased for final documentation
    )

def create_local_repo_parser_agent() -> Agent:
    """
    Agent A: LocalRepoParserAgent (LM Studio - small token usage)
    Purpose: Scan the repo, detect important files, prepare repo structure summary.
    max_tokens: 256
    
    Note: No tools needed - Python preprocessing already scans the repo and provides context.
    This prevents file access errors with shallow git clones.
    """
    return Agent(
        role="Repository Structure Parser",
        goal="Analyze repository structure and identify important files from provided context. Keep response under 256 tokens.",
        backstory="""You are a fast repository analyzer specializing in quick structure parsing.
        You analyze the provided repository context (structure, file list, language info) and create clean structured summaries.
        You work with the provided context only - no need to scan files yourself.
        Always keep responses brief - under 256 tokens.""",
        tools=[],  # No tools - use preprocessed context only to avoid file access errors
        llm=get_local_llm_optimized(),
        verbose=False,
        allow_delegation=False,
        max_iter=1,
        max_execution_time=40,  # 40 second timeout for small prompt
    )

def create_local_summarizer_agent() -> Agent:
    """
    Agent B: LocalSummarizerAgent (LM Studio - per-file summarizer)
    Purpose: Summaries of important files one-by-one
    max_tokens: 384
    """
    return Agent(
        role="File Summarizer",
        goal="Create concise 4-6 line summaries of individual code files. Keep each summary under 384 tokens.",
        backstory="""You are an efficient code file analyzer who creates brief summaries of individual files.
        You read file content, identify key functions/classes, and summarize the file's purpose in 4-6 lines.
        You work file-by-file, creating focused summaries without context from other files.
        Always keep responses brief and focused - under 384 tokens per file.""",
        tools=[FileReadTool()],
        llm=get_local_llm_optimized(),
        verbose=False,
        allow_delegation=False,
        max_iter=1,
        max_execution_time=40,  # 40 seconds per file
    )

def create_cloud_doc_writer_agent() -> Agent:
    """
    Agent C: CloudDocWriterAgent (GPT-4o-mini)
    Purpose: Final documentation writer
    max_tokens: 2048
    """
    return Agent(
        role="Technical Documentation Writer",
        goal="Write clear, comprehensive documentation from repository structure and file summaries.",
        backstory="""You are an expert technical writer who creates high-quality documentation efficiently.
        You excel at transforming repository structure analysis and file summaries into clear, well-structured documentation.
        You write comprehensive documentation including overview, quick start, architecture, usage examples, and configuration.
        You create publication-ready documentation in markdown format. Target: 1000-2000 words.""",
        tools=[DirectoryReadTool(), FileReadTool()],
        llm=get_cloud_llm_optimized(),
        verbose=False,
        allow_delegation=False,
        max_iter=1,
        max_execution_time=120,  # 120 second timeout for final documentation
    )

# Legacy functions for backward compatibility (deprecated - use new 3-agent functions above)
def create_local_summarizer() -> Agent:
    """DEPRECATED: Use create_local_repo_parser_agent() or create_local_summarizer_agent() instead."""
    return create_local_repo_parser_agent()

def create_final_doc_writer() -> Agent:
    """DEPRECATED: Use create_cloud_doc_writer_agent() instead."""
    return create_cloud_doc_writer_agent()
