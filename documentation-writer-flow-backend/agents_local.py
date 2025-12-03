"""
Local agents using LM Studio for code analysis, embeddings, and planning.
Optimized for Windows 12GB RAM systems.
"""
from crewai import Agent, LLM
from crewai_tools import (
    DirectoryReadTool,
    FileReadTool,
    WebsiteSearchTool
)
from config import get_local_llm_config, EMBEDDING_MODEL

def get_local_llm():
    """Initialize local LLM using LM Studio via OpenAI-compatible API."""
    config = get_local_llm_config()
    
    # Use CrewAI LLM class with openai/ prefix for LM Studio (OpenAI-compatible API)
    # Format: openai/model-name with custom base_url
    model_name = f"openai/{config['model']}"
    
    return LLM(
        model=model_name,
        base_url=config["base_url"],
        api_key=config["api_key"],
        temperature=config.get("temperature", 0.7)
    )

def create_local_code_analyzer() -> Agent:
    """Agent for analyzing code structure and understanding codebase."""
    return Agent(
        role="Code Analyzer",
        goal="Analyze code structure, identify key components, understand architecture, and extract important patterns",
        backstory="""You are an expert code analyst with deep understanding of software architecture.
        You excel at reading code, understanding patterns, and identifying key components.
        You work efficiently with local resources to analyze codebases.""",
        tools=[
            DirectoryReadTool(),
            FileReadTool()
        ],
        llm=get_local_llm(),
        verbose=True,
        allow_delegation=False
    )

def create_local_embedder() -> Agent:
    """Agent for creating embeddings and semantic search."""
    return Agent(
        role="Embedding Specialist",
        goal="Create embeddings for code documentation, search for relevant information, and perform semantic analysis",
        backstory="""You specialize in creating embeddings and performing semantic search.
        You help find relevant documentation, code examples, and related information.
        You work with local embedding models to keep processing fast and private.""",
        tools=[
            DirectoryReadTool(),
            FileReadTool(),
            WebsiteSearchTool(
                website="https://mermaid.js.org/intro/",
                config=dict(
                    embedder=dict(
                        provider="openai",  # Can use OpenAI embeddings or local
                        config=dict(
                            model=EMBEDDING_MODEL,
                        ),
                    )
                )
            )
        ],
        llm=get_local_llm(),
        verbose=True,
        allow_delegation=False
    )

def create_outline_planner() -> Agent:
    """Agent for creating documentation outlines and structure."""
    return Agent(
        role="Documentation Planner",
        goal="Create comprehensive documentation outlines, structure content, and plan documentation sections",
        backstory="""You are a technical documentation planner with expertise in organizing information.
        You create clear, logical outlines for documentation that help readers understand complex systems.
        You work efficiently to plan documentation structure.""",
        tools=[
            DirectoryReadTool(),
            FileReadTool()
        ],
        llm=get_local_llm(),
        verbose=True,
        allow_delegation=False
    )

def create_quality_checker() -> Agent:
    """Agent for quality checking and validation."""
    return Agent(
        role="Quality Assurance Specialist",
        goal="Review documentation for accuracy, completeness, clarity, and adherence to standards",
        backstory="""You are a meticulous quality assurance specialist who ensures documentation meets high standards.
        You check for accuracy, completeness, clarity, and proper formatting.
        You catch errors and suggest improvements.""",
        tools=[
            DirectoryReadTool(),
            FileReadTool()
        ],
        llm=get_local_llm(),
        verbose=True,
        allow_delegation=False
    )

