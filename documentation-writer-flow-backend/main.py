"""
Main entry point for documentation generation flow.
"""
# Apply compatibility patches first
import compat_patch

import nest_asyncio
nest_asyncio.apply()

from documentation_flow import CreateDocumentationFlow
from config import validate_config, LM_STUDIO_BASE_URL, DOCS_DIR
from pathlib import Path
import urllib.request
import urllib.error

# FastAPI imports
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from starlette.concurrency import run_in_threadpool
import logging
from typing import Optional
import sys

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def check_lm_studio_connection(base_url: str = LM_STUDIO_BASE_URL) -> bool:
    """Check if LM Studio is running and accessible."""
    try:
        # Try to connect to LM Studio API
        req = urllib.request.Request(f"{base_url.replace('/v1', '')}/v1/models")
        with urllib.request.urlopen(req, timeout=5) as response:
            return response.status == 200
    except (urllib.error.URLError, OSError, TimeoutError):
        return False

def run_doc_flow(repo_url: str, optimized: bool = False) -> list[str]:
    """
    Run the documentation generation flow.
    
    Args:
        repo_url: GitHub repository URL
        optimized: If True, use optimized flow (10-20 seconds). If False, use full flow.
    
    Returns:
        List of generated documentation file paths
    """
    import time
    start_time = time.time()
    
    logger.info(f"Starting documentation generation (optimized={optimized}) for: {repo_url}")
    
    # Validate configuration
    config_errors = validate_config()
    if config_errors:
        raise ValueError(f"Configuration errors: {', '.join(config_errors)}")
    
    # Check LM Studio connection
    if not check_lm_studio_connection():
        raise ConnectionError(
            f"LM Studio is not accessible at {LM_STUDIO_BASE_URL}. "
            "Please ensure LM Studio is running with DeepSeek-R1-1.5B model loaded."
        )
    
    # Run the flow (optimized or standard)
    if optimized:
        from documentation_flow_optimized import CreateDocumentationFlowOptimized
        flow = CreateDocumentationFlowOptimized()
        logger.info("Using optimized flow for fast execution (10-20 seconds)")
    else:
        flow = CreateDocumentationFlow()
        logger.info("Using standard flow")
    
    flow_result = flow.kickoff(inputs={"project_url": repo_url})
    
    # Extract docs list from flow result
    if hasattr(flow_result, 'state') and hasattr(flow_result.state, 'docs'):
        docs = flow_result.state.docs
        # Log performance if available
        if hasattr(flow_result.state, 'performance_log'):
            logger.info("Performance breakdown:")
            for log in flow_result.state.performance_log:
                logger.info(f"  {log['step']}: {log['time_seconds']:.2f}s")
    elif hasattr(flow_result, 'docs'):
        docs = flow_result.docs
    elif isinstance(flow_result, list):
        docs = flow_result
    else:
        # Fallback: check the state directly from the flow
        if hasattr(flow, 'state') and hasattr(flow.state, 'docs'):
            docs = flow.state.docs
        else:
            docs = []
    
    elapsed = time.time() - start_time
    logger.info(f"Documentation generation completed in {elapsed:.2f} seconds. Generated {len(docs)} files.")
    
    return docs

def get_repo_name_from_url(repo_url: str) -> str:
    """Extract repository name from GitHub URL and create safe folder name."""
    import re
    
    # Parse URL to extract base repo
    url = repo_url
    
    # Remove /tree/... paths from GitHub URL
    tree_match = re.search(r'/tree/([^/]+)(/.*)?$', url)
    if tree_match:
        base_url = re.sub(r'/tree/.*$', '', url)
    else:
        base_url = url
    
    # Convert to .git URL if needed
    if not base_url.endswith('.git'):
        if base_url.endswith('/'):
            base_url = base_url[:-1]
        base_url = base_url + '.git'
    
    # Extract repo name
    repo_name = base_url.split("/")[-1].replace(".git", "")
    
    # Create safe folder name (remove special characters)
    safe_repo_name = "".join(c if c.isalnum() or c in ('-', '_') else '_' for c in repo_name)
    
    return safe_repo_name

def run_documentation_pipeline(repo_url: str, optimized: bool = True, workspace: Optional[str] = None) -> str:
    """
    Run the documentation pipeline and return combined markdown.
    
    Args:
        repo_url (str): GitHub repository URL
        optimized (bool): Use optimized flow (default: True for 10-20 second execution)
        workspace (str): Optional workspace directory for isolation (default: None)
        
    Returns:
        str: Combined markdown documentation from all generated files
        
    Raises:
        ValueError: If repo_url is invalid or configuration errors occur
        ConnectionError: If LM Studio is not accessible
        FileNotFoundError: If generated documentation files are not found
        Exception: For other errors during documentation generation
    """
    import time
    import os
    import re
    pipeline_start = time.time()
    
    logger.info(f"Starting documentation pipeline (optimized={optimized}) for: {repo_url}")
    
    # Extract repo name for folder organization
    repo_name = get_repo_name_from_url(repo_url)
    logger.info(f"Repository name: {repo_name}")
    
    # Use workspace if provided for isolation
    # Patch config.WORKDIR temporarily for this request
    original_workdir_value = None
    if workspace:
        import config
        original_workdir_value = config.WORKDIR
        config.WORKDIR = workspace
        logger.info(f"Using isolated workspace: {workspace} (WORKDIR={config.WORKDIR})")
    
    # Validate repo URL format
    if not repo_url or not isinstance(repo_url, str):
        raise ValueError("Invalid repository URL: must be a non-empty string")
    
    if not repo_url.startswith(("http://", "https://")):
        raise ValueError("Invalid repository URL format: must start with http:// or https://")
    
    try:
        # Run the documentation flow (returns list of file paths)
        logger.info("Calling run_doc_flow...")
        file_paths = run_doc_flow(repo_url, optimized=optimized)
        logger.info(f"run_doc_flow returned: {type(file_paths)}, length: {len(file_paths) if isinstance(file_paths, list) else 'N/A'}")
        
        if not file_paths or not isinstance(file_paths, list):
            raise ValueError(f"Invalid return value from run_doc_flow: expected list, got {type(file_paths)}")
            
    except Exception as e:
        logger.error(f"Error in run_doc_flow: {str(e)}")
        # Restore original WORKDIR before raising
        if workspace and original_workdir_value is not None:
            import config
            config.WORKDIR = original_workdir_value
        raise
    
    # Read and combine all documentation files from repo-specific folder
    combined_markdown = []
    
    # Look in repo-specific folder: docs/{repo_name}/
    docs_dir = Path(DOCS_DIR) / repo_name
    
    logger.info(f"Checking for documentation files in: {docs_dir}")
    
    if not docs_dir.exists():
        # Restore original WORKDIR before raising
        if workspace and original_workdir_value is not None:
            import config
            config.WORKDIR = original_workdir_value
        raise FileNotFoundError(f"Documentation directory not found: {docs_dir}")
    
    # Get all .mdx and .md files from repo-specific docs directory
    doc_files_mdx = sorted(docs_dir.glob("*.mdx"))
    doc_files_md = sorted(docs_dir.glob("*.md"))
    doc_files = sorted(set(doc_files_mdx + doc_files_md))  # Combine and deduplicate
    logger.info(f"Found {len(doc_files)} documentation files (.mdx/.md) in {docs_dir}")
    
    if not doc_files:
        # Restore original WORKDIR before raising
        if workspace and original_workdir_value is not None:
            import config
            config.WORKDIR = original_workdir_value
        raise FileNotFoundError(f"No documentation files (.mdx/.md) found in {docs_dir}")
    
    # Prioritize FINAL_DOCUMENTATION.md if it exists, otherwise combine all files
    final_doc_path = docs_dir / "FINAL_DOCUMENTATION.md"
    if final_doc_path.exists():
        # Return FINAL_DOCUMENTATION.md as the primary content
        logger.info(f"Found FINAL_DOCUMENTATION.md, using as primary content")
        try:
            result = final_doc_path.read_text(encoding="utf-8")
            logger.info(f"Returning FINAL_DOCUMENTATION.md content ({len(result)} characters)")
        except Exception as e:
            logger.warning(f"Error reading FINAL_DOCUMENTATION.md: {str(e)}, falling back to combining all files")
            # Fallback: combine all files
            for doc_file in doc_files:
                try:
                    content = doc_file.read_text(encoding="utf-8")
                    combined_markdown.append(f"# {doc_file.stem.replace('_', ' ').title()}\n\n{content}\n\n---\n\n")
                except Exception as e2:
                    logger.warning(f"Error reading file {doc_file}: {str(e2)}")
            result = "\n".join(combined_markdown) if combined_markdown else ""
    else:
        # Combine all files if FINAL_DOCUMENTATION.md doesn't exist
        for doc_file in doc_files:
            try:
                content = doc_file.read_text(encoding="utf-8")
                combined_markdown.append(f"# {doc_file.stem.replace('_', ' ').title()}\n\n{content}\n\n---\n\n")
            except Exception as e:
                # Continue with other files even if one fails
                logger.warning(f"Error reading file {doc_file}: {str(e)}")
                combined_markdown.append(f"# {doc_file.stem.replace('_', ' ').title()}\n\n*Error reading file: {str(e)}*\n\n---\n\n")
        
        result = "\n".join(combined_markdown)
    logger.info(f"Combined markdown length: {len(result)} characters")
    
    # Restore original WORKDIR after successful completion
    if workspace and original_workdir_value is not None:
        import config
        config.WORKDIR = original_workdir_value
    
    return result

# FastAPI app instance
app = FastAPI(title="Documentation Generator API", version="1.0.0")

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3005",
        "http://127.0.0.1:3005",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic model for request
class RepoRequest(BaseModel):
    repo_url: str

# Pydantic model for response
class DocumentationResponse(BaseModel):
    documentation: str

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok", "service": "documentation-generator"}

@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "service": "Documentation Generator API",
        "version": "1.0.0",
        "endpoints": {
            "generate-docs": "POST /generate-docs",
            "health": "GET /health"
        }
    }

@app.post("/generate-docs", response_model=DocumentationResponse)
async def generate_docs(request: RepoRequest):
    """
    Generate documentation for a GitHub repository.
    
    Args:
        request: RepoRequest containing repo_url
        
    Returns:
        DocumentationResponse with combined markdown documentation
        
    Raises:
        HTTPException: For various error conditions
    """
    import uuid
    import os
    import shutil
    
    repo_url = request.repo_url.strip() if request.repo_url else ""
    logger.info(f"Documentation generation request received for: {repo_url}")
    
    # Create per-request workspace for concurrency safety
    import tempfile
    workspace_base = os.path.join(tempfile.gettempdir(), "workspaces")
    os.makedirs(workspace_base, exist_ok=True)
    workspace = os.path.join(workspace_base, str(uuid.uuid4()))
    os.makedirs(workspace, exist_ok=True)
    logger.info(f"Created isolated workspace: {workspace}")
    
    try:
        # Validate repo URL
        if not repo_url:
            logger.error("Empty repository URL provided")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid repository URL: URL cannot be empty"
            )
        
        logger.info(f"Starting documentation generation pipeline for: {repo_url}")
        
        # Run documentation pipeline in thread pool (since it's sync)
        # Use optimized flow by default for fast execution (10-20 seconds)
        # Pass workspace for isolation
        markdown = await run_in_threadpool(run_documentation_pipeline, repo_url, True, workspace)
        
        logger.info(f"Documentation generation completed successfully. Markdown length: {len(markdown)} characters")
        
        # Clean up workspace after pipeline finishes
        try:
            if os.path.exists(workspace):
                shutil.rmtree(workspace, ignore_errors=True)
                logger.info(f"Cleaned up workspace: {workspace}")
        except Exception as e:
            logger.warning(f"Failed to clean up workspace {workspace}: {str(e)}")
        
        return DocumentationResponse(documentation=markdown)
    
    except HTTPException:
        # Re-raise HTTPException as-is (from FastAPI)
        raise
    
    except ValueError as e:
        # Invalid repo URL or configuration errors
        logger.error(f"ValueError in documentation generation: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid request: {str(e)}"
        )
    
    except ConnectionError as e:
        # LM Studio connection failure
        logger.error(f"ConnectionError in documentation generation: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Service unavailable: {str(e)}"
        )
    
    except FileNotFoundError as e:
        # Documentation files not found
        logger.error(f"FileNotFoundError in documentation generation: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Documentation not found: {str(e)}"
        )
    
    except Exception as e:
        # Unknown errors - check if documentation was still created despite the error
        import traceback
        error_traceback = traceback.format_exc()
        logger.error(f"Unexpected error in documentation generation: {str(e)}\n{error_traceback}")
        
        # Check if documentation files exist - if they do, return success anyway
        docs_dir = Path(DOCS_DIR)
        if docs_dir.exists():
            doc_files = list(docs_dir.glob("*.mdx"))
            if doc_files:
                logger.warning(f"Error occurred but {len(doc_files)} documentation files exist. Returning them anyway.")
                try:
                    # Read and combine all documentation files
                    combined_markdown = []
                    for doc_file in sorted(doc_files):
                        try:
                            content = doc_file.read_text(encoding="utf-8")
                            combined_markdown.append(f"# {doc_file.stem.replace('_', ' ').title()}\n\n{content}\n\n---\n\n")
                        except Exception as read_error:
                            logger.warning(f"Error reading file {doc_file}: {str(read_error)}")
                    
                    if combined_markdown:
                        result = "\n".join(combined_markdown)
                        logger.info(f"Returning {len(doc_files)} documentation files despite error: {str(e)}")
                        return DocumentationResponse(documentation=result)
                except Exception as read_error:
                    logger.error(f"Failed to read documentation files: {str(read_error)}")
        
        # If no docs exist, return the error
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )

if __name__ == "__main__":
    # Check if running as server (with --server flag) or CLI mode
    if len(sys.argv) > 1 and sys.argv[1] == "--server":
        # Run as FastAPI server with increased timeouts for long-running CrewAI tasks
        import uvicorn
        from uvicorn import Config
        
        logger.info("Starting FastAPI server with extended timeouts for long-running tasks...")
        logger.info("Timeout settings: timeout_keep_alive=1800s, timeout_graceful_shutdown=1800s")
        
        config = Config(
            app="main:app",
            host="0.0.0.0",
            port=8004,
            timeout_keep_alive=1800,  # 30 minutes - keep connections alive for long requests
            timeout_graceful_shutdown=1800,  # 30 minutes - wait for tasks to complete on shutdown
            reload=False  # Disable reload for production stability
        )
        server = uvicorn.Server(config)
        server.run()
    else:
        # Original CLI functionality preserved
        repo_url = input("Enter the GitHub repository URL: ")
        try:
            result = run_doc_flow(repo_url)
            print(f"\n✅ Documentation generated successfully!")
            print(f"📁 Files created: {len(result)}")
            for doc_file in result:
                print(f"   - {doc_file}")
        except Exception as e:
            print(f"\n❌ Error: {e}")
