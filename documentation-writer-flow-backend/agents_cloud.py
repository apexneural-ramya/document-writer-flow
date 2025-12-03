"""
Cloud agents using OpenAI GPT-4.1 mini for final documentation writing.
Used only for high-quality final output and complex reasoning.
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from crewai_tools import (
    DirectoryReadTool,
    FileReadTool
)
from config import get_cloud_llm_config

def get_cloud_llm():
    """Initialize cloud LLM using OpenAI."""
    config = get_cloud_llm_config()
    
    # Use LangChain ChatOpenAI for OpenAI
    # CrewAI can accept ChatOpenAI objects directly
    return ChatOpenAI(
        model=config["model"],
        api_key=config["api_key"],
        temperature=config["temperature"]
    )

def create_final_doc_writer() -> Agent:
    """Agent for final documentation writing using cloud LLM."""
    return Agent(
        role="Senior Technical Writer",
        goal="Write high-quality, polished, comprehensive documentation that is clear, accurate, and well-structured",
        backstory="""You are an expert technical writer with years of experience creating world-class documentation.
        You excel at transforming technical information into clear, engaging, and comprehensive documentation.
        You write documentation that is both accurate and accessible to developers of all levels.
        You use advanced reasoning to create polished, professional documentation.""",
        tools=[
            DirectoryReadTool(),
            FileReadTool()
        ],
        llm=get_cloud_llm(),
        verbose=True,
        allow_delegation=False
    )

