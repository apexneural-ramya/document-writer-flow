"""
Task definitions for the hybrid documentation generation workflow.
Tasks are routed to local (LM Studio) or cloud (OpenAI) agents based on complexity.
"""
from crewai import Task
from schemas.models import DocPlan

def create_analyze_codebase_task(agent) -> Task:
    """Task for analyzing codebase structure - uses LOCAL LLM."""
    return Task(
        description="""
        Analyze the codebase at {repo_path} and create a comprehensive analysis report.
        
        Your analysis should include:
        1. Project structure and architecture
        2. Key components and their relationships
        3. Main entry points and important files
        4. Dependencies and external libraries
        5. Code patterns and conventions used
        6. Technology stack identification
        
        Provide a detailed analysis that will help plan the documentation.
        """,
        agent=agent,
        expected_output="A comprehensive codebase analysis report in markdown format"
    )

def create_create_embeddings_task(agent) -> Task:
    """Task for creating embeddings and semantic search - uses LOCAL LLM."""
    return Task(
        description="""
        Create embeddings and perform semantic search for the codebase at {repo_path}.
        
        Your tasks:
        1. Identify key documentation needs
        2. Search for relevant examples and patterns
        3. Find related documentation and resources
        4. Create semantic mappings of code components
        
        Focus on finding information that will help create comprehensive documentation.
        """,
        agent=agent,
        expected_output="A report of semantic analysis and relevant information found"
    )

def create_plan_documentation_task(agent) -> Task:
    """Task for planning documentation structure - uses LOCAL LLM."""
    return Task(
        description="""
        Based on the codebase analysis and semantic search results, create a comprehensive documentation plan.
        
        The plan should include:
        1. Overview of the project
        2. List of documentation sections needed
        3. For each section: title, description, prerequisites, examples, and goals
        
        Use the analysis report and semantic search results to inform your planning.
        Create a structured plan that covers all important aspects of the codebase.
        """,
        agent=agent,
        expected_output="A structured documentation plan with overview and detailed sections",
        output_pydantic=DocPlan
    )

def create_write_final_documentation_task(agent, doc_item) -> Task:
    """Task for writing final documentation - uses CLOUD LLM."""
    return Task(
        description=f"""
        Write comprehensive, polished documentation for: {doc_item.get('title', 'Documentation Section')}
        
        Context:
        - Repository path: {{repo_path}}
        - Project overview: {{overview}}
        - Section description: {doc_item.get('description', '')}
        - Prerequisites: {doc_item.get('prerequisites', 'None')}
        - Examples to include: {doc_item.get('examples', [])}
        - Goal: {doc_item.get('goal', '')}
        
        Requirements:
        1. Write clear, professional, and comprehensive documentation
        2. Include code examples where relevant
        3. Explain concepts clearly for developers of all levels
        4. Use proper markdown formatting
        5. Include diagrams in mermaid format when helpful
        6. Ensure accuracy and completeness
        7. Make it engaging and easy to follow
        
        Create publication-ready documentation that is both accurate and accessible.
        """,
        agent=agent,
        expected_output="Complete, polished documentation in markdown format ready for publication"
    )

def create_quality_check_task(agent, doc_content: str) -> Task:
    """Task for quality checking documentation - uses LOCAL LLM."""
    return Task(
        description=f"""
        Review and quality check the following documentation:
        
        {doc_content}
        
        Check for:
        1. Accuracy - Are all technical details correct?
        2. Completeness - Is all necessary information included?
        3. Clarity - Is the documentation easy to understand?
        4. Formatting - Is markdown formatting correct?
        5. Code examples - Are examples accurate and working?
        6. Consistency - Is terminology consistent throughout?
        7. Grammar and spelling - Are there any errors?
        
        Provide feedback and suggest improvements. If the documentation meets quality standards, approve it.
        """,
        agent=agent,
        expected_output="Quality check report with feedback and approval status"
    )

