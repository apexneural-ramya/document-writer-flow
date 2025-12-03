"""
Crew orchestration for hybrid documentation generation workflow.
Routes tasks between local (LM Studio) and cloud (OpenAI) agents.
Full 5-agent architecture with separate crews for each step.
"""
from crewai import Crew
from agents_local import (
    create_local_code_analyzer,
    create_local_embedder,
    create_outline_planner,
    create_quality_checker
)
from agents_cloud import create_final_doc_writer
from tasks import (
    create_analyze_codebase_task,
    create_create_embeddings_task,
    create_plan_documentation_task,
    create_write_final_documentation_task,
    create_quality_check_task
)

def create_analyze_codebase_crew():
    """Crew for codebase analysis using LOCAL LLM - Step 2."""
    code_analyzer = create_local_code_analyzer()
    analyze_task = create_analyze_codebase_task(code_analyzer)
    
    return Crew(
        agents=[code_analyzer],
        tasks=[analyze_task],
        verbose=True
    )

def create_embeddings_crew():
    """Crew for creating embeddings using LOCAL LLM - Step 3."""
    embedder = create_local_embedder()
    embedding_task = create_create_embeddings_task(embedder)
    
    return Crew(
        agents=[embedder],
        tasks=[embedding_task],
        verbose=True
    )

def create_planning_crew():
    """Crew for documentation planning using LOCAL LLM - Step 4."""
    planner = create_outline_planner()
    planning_task = create_plan_documentation_task(planner)
    
    return Crew(
        agents=[planner],
        tasks=[planning_task],
        verbose=True
    )

def create_documentation_crew(doc_item: dict):
    """Crew for writing final documentation using CLOUD LLM - Step 5."""
    writer = create_final_doc_writer()
    writing_task = create_write_final_documentation_task(writer, doc_item)
    
    return Crew(
        agents=[writer],
        tasks=[writing_task],
        verbose=True
    )

def create_quality_crew(doc_content: str):
    """Crew for quality checking using LOCAL LLM - Step 6."""
    checker = create_quality_checker()
    quality_task = create_quality_check_task(checker, doc_content)
    
    return Crew(
        agents=[checker],
        tasks=[quality_task],
        verbose=True
    )

# Legacy function for backward compatibility (deprecated)
def create_analysis_crew():
    """DEPRECATED: Use create_analyze_codebase_crew() and create_embeddings_crew() separately."""
    code_analyzer = create_local_code_analyzer()
    embedder = create_local_embedder()
    
    analyze_task = create_analyze_codebase_task(code_analyzer)
    embedding_task = create_create_embeddings_task(embedder)
    
    return Crew(
        agents=[code_analyzer, embedder],
        tasks=[analyze_task, embedding_task],
        verbose=True
    )
