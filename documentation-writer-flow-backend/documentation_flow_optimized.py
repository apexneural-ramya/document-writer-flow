"""
3-agent documentation generation flow for stable, timeout-free execution (12-20 seconds).
Flow: clone_repo → preprocess_repo → parse_repo → summarize_files → generate_docs
Uses small tasks to prevent LM Studio timeouts.
"""
import subprocess
import time
import json
from shutil import rmtree
from typing import List, Dict, Any
from pathlib import Path
from pydantic import BaseModel
from crewai.flow.flow import Flow, listen, start
from config import WORKDIR, DOCS_DIR
from crew_optimized import (
    create_parse_repo_crew,
    create_summarize_files_crew,
    create_generate_docs_crew
)
from preprocessor import (
    scan_repository,
    extract_file_summaries,
    generate_context_summary
)
from utils import remove_readonly

class DocumentationState(BaseModel):
    """State for the optimized documentation flow."""
    project_url: str = ""
    repo_path: Path = WORKDIR
    repo_name: str = ""  # Repository name for folder organization
    branch: str = ""
    subdirectory: str = ""
    docs: List[str] = []
    repo_context: str = ""
    repo_structure: Dict[str, Any] = {}  # Output from parse_repo task
    file_summaries: List[Dict[str, str]] = []  # Output from summarize_files task
    performance_log: List[dict] = []

def log_step(state: DocumentationState, step_name: str, start_time: float):
    """Log performance metrics for each step."""
    elapsed = time.time() - start_time
    log_entry = {
        "step": step_name,
        "time_seconds": round(elapsed, 2),
        "timestamp": time.time()
    }
    state.performance_log.append(log_entry)
    print(f"[PERF] {step_name}: {elapsed:.2f}s")
    return log_entry

class CreateDocumentationFlowOptimized(Flow[DocumentationState]):
    """Optimized flow for fast documentation generation with 3-agent architecture."""
    
    @start()
    def clone_repo(self):
        """Clone the repository - fast execution."""
        step_start = time.time()
        import re
        print(f"# [Step 1] Cloning repository: {self.state.project_url}\n")
        
        # Parse URL to extract base repo, branch, and subdirectory
        url = self.state.project_url
        
        tree_match = re.search(r'/tree/([^/]+)(/.*)?$', url)
        if tree_match:
            self.state.branch = tree_match.group(1)
            subdir_path = tree_match.group(2) or ""
            if subdir_path.startswith('/'):
                subdir_path = subdir_path[1:]
            self.state.subdirectory = subdir_path
            base_url = re.sub(r'/tree/.*$', '', url)
        else:
            self.state.branch = ""
            self.state.subdirectory = ""
            base_url = url
        
        # Convert to .git URL if needed
        if not base_url.endswith('.git'):
            if base_url.endswith('/'):
                base_url = base_url[:-1]
            base_url = base_url + '.git'
        
        repo_name = base_url.split("/")[-1].replace(".git", "")
        self.state.repo_name = repo_name  # Store repo name for docs folder
        self.state.repo_path = Path(f"{WORKDIR}/{repo_name}")
        
        # Check if directory exists and remove it (with retry for concurrent access)
        max_retries = 3
        for retry in range(max_retries):
            if self.state.repo_path.exists():
                try:
                    rmtree(self.state.repo_path, onexc=remove_readonly)
                    print(f"# Removed existing directory (attempt {retry + 1})\n")
                    # Wait a bit for filesystem to sync
                    time.sleep(0.1)
                    break
                except Exception as e:
                    if retry == max_retries - 1:
                        print(f"# Warning: Could not remove existing directory: {e}\n")
                        print(f"# Will attempt to continue with existing directory...\n")
                    else:
                        print(f"# Warning: Failed to remove directory, retrying... ({e})\n")
                        time.sleep(0.5)
        
        # Clone with timeout
        clone_cmd = ["git", "clone"]
        if self.state.branch:
            clone_cmd.extend(["--branch", self.state.branch, "--single-branch", "--depth", "1"])
        else:
            clone_cmd.extend(["--depth", "1"])
        clone_cmd.extend([base_url, str(self.state.repo_path)])
        
        try:
            subprocess.run(clone_cmd, check=True, capture_output=True, text=True, timeout=60)
        except subprocess.TimeoutExpired:
            if self.state.repo_path.exists() and any(self.state.repo_path.iterdir()):
                print(f"# Warning: Git clone timed out, but directory exists. Continuing...\n")
            else:
                raise RuntimeError(f"Git clone timed out")
        except subprocess.CalledProcessError as e:
            error_msg = e.stderr if e.stderr else e.stdout if e.stdout else f"Exit code {e.returncode}"
            # Check if directory exists with content (may have been partially created or already exists)
            if self.state.repo_path.exists():
                try:
                    if any(self.state.repo_path.iterdir()):
                        print(f"# Warning: Git clone returned error, but directory exists with content.\n")
                        print(f"# Error was: {error_msg}\n")
                        print(f"# Continuing with existing directory: {self.state.repo_path}\n")
                    else:
                        # Directory exists but is empty - try to remove and retry once
                        print(f"# Warning: Directory exists but is empty. Removing and retrying...\n")
                        try:
                            rmtree(self.state.repo_path, onexc=remove_readonly)
                            # Retry clone once
                            subprocess.run(clone_cmd, check=True, capture_output=True, text=True, timeout=60)
                        except Exception as retry_error:
                            raise RuntimeError(f"Git clone failed even after retry: {error_msg}")
                except Exception as check_error:
                    # Can't check directory, raise original error
                    raise RuntimeError(f"Git clone failed: {error_msg}")
            else:
                # Directory doesn't exist - this is a real error
                raise RuntimeError(f"Git clone failed: {error_msg}")
        
        # Update repo_path to subdirectory if specified
        if self.state.subdirectory:
            subdir_path = self.state.repo_path / self.state.subdirectory
            if subdir_path.exists():
                self.state.repo_path = subdir_path
        
        log_step(self.state, "clone_repo", step_start)
        return self.state
    
    @listen(clone_repo)
    def preprocess_repo(self):
        """Fast Python preprocessing - no LLM calls."""
        step_start = time.time()
        print(f"# [Step 2] Preprocessing repository: {self.state.repo_path}\n")
        
        # Scan repository structure
        repo_info = scan_repository(self.state.repo_path, max_files=15)
        
        # Generate context summary
        context = generate_context_summary(repo_info)
        
        self.state.repo_context = context
        log_step(self.state, "preprocess_repo", step_start)
        return self.state
    
    @listen(preprocess_repo)
    def parse_repo(self):
        """Task 1: Parse repository structure using LocalRepoParserAgent."""
        step_start = time.time()
        print(f"# [Step 3] Parsing repository structure with LocalRepoParserAgent\n")
        
        try:
            parse_crew = create_parse_repo_crew(self.state.repo_context)
            result = parse_crew.kickoff()
            
            # Parse result to extract repo structure
            result_text = result.raw if hasattr(result, 'raw') else str(result)
            
            # Try to parse JSON from result
            try:
                # Extract JSON from result if it's embedded in text
                json_start = result_text.find('{')
                json_end = result_text.rfind('}') + 1
                if json_start >= 0 and json_end > json_start:
                    json_str = result_text[json_start:json_end]
                    self.state.repo_structure = json.loads(json_str)
                    print(f"# Successfully parsed repository structure from agent response\n")
                else:
                    raise ValueError("No JSON found in response")
            except (json.JSONDecodeError, AttributeError, ValueError) as e:
                print(f"# Warning: Could not parse JSON from agent response: {e}\n")
                print(f"# Using fallback: creating structure from preprocessor data\n")
                raise  # Re-raise to trigger fallback
                
        except Exception as e:
            # Fallback: use preprocessor data if agent fails
            print(f"# Warning: Agent parsing failed ({type(e).__name__}: {e})\n")
            print(f"# Using fallback: creating structure from preprocessor data\n")
            repo_info = scan_repository(self.state.repo_path, max_files=15)
            self.state.repo_structure = {
                "structure": repo_info.get('structure', []),
                "important_files": [
                    {"path": f['path'], "purpose": "file"} 
                    for f in repo_info.get('important_files', [])[:10]
                ],
                "language": repo_info.get('language', 'unknown')
            }
        
        log_step(self.state, "parse_repo", step_start)
        return self.state
    
    @listen(parse_repo)
    def summarize_files(self):
        """Task 2: Summarize important files one-by-one using LocalSummarizerAgent."""
        step_start = time.time()
        print(f"# [Step 4] Summarizing files with LocalSummarizerAgent\n")
        
        # Get list of important files from repo_structure
        important_files = []
        if isinstance(self.state.repo_structure, dict):
            important_files = [
                f.get('path', '') for f in self.state.repo_structure.get('important_files', [])
            ]
        
        # Fallback to preprocessor if no files found
        if not important_files:
            repo_info = scan_repository(self.state.repo_path, max_files=10)
            important_files = [f['path'] for f in repo_info.get('important_files', [])[:10]]
        
        # Limit to max 8 files to prevent timeout
        important_files = important_files[:8]
        
        file_summaries = []
        for file_path_str in important_files:
            file_path = self.state.repo_path / file_path_str
            if not file_path.exists() or not file_path.is_file():
                continue
            
            try:
                # Read file content
                file_content = file_path.read_text(encoding='utf-8', errors='ignore')
                
                # Limit file content size
                if len(file_content) > 3000:
                    file_content = file_content[:3000] + "\n... [truncated]"
                
                # Summarize file using LocalSummarizerAgent
                summarize_crew = create_summarize_files_crew(file_path_str, file_content)
                result = summarize_crew.kickoff()
                
                summary_text = result.raw if hasattr(result, 'raw') else str(result)
                
                file_summaries.append({
                    "file": file_path_str,
                    "summary": summary_text[:500]  # Limit summary length
                })
                
                print(f"  ✓ Summarized: {file_path_str}")
                
            except Exception as e:
                print(f"  ⚠ Skipped {file_path_str}: {str(e)}")
                # Continue with next file even if one fails
                continue
        
        self.state.file_summaries = file_summaries
        log_step(self.state, "summarize_files", step_start)
        return self.state
    
    @listen(summarize_files)
    def generate_docs(self):
        """Task 3: Generate final documentation using CloudDocWriterAgent."""
        step_start = time.time()
        print(f"# [Step 5] Generating documentation with CloudDocWriterAgent\n")
        
        doc_crew = create_generate_docs_crew(
            self.state.repo_structure,
            self.state.file_summaries
        )
        result = doc_crew.kickoff()
        
        doc_content = result.raw if hasattr(result, 'raw') else str(result)
        
        # Save documentation in repo-specific folder
        repo_name = self.state.repo_name or "unknown_repo"
        # Create safe folder name (remove special characters)
        safe_repo_name = "".join(c if c.isalnum() or c in ('-', '_') else '_' for c in repo_name)
        
        docs_dir = Path(DOCS_DIR) / safe_repo_name
        docs_dir.mkdir(parents=True, exist_ok=True)
        
        doc_path = docs_dir / "documentation.mdx"
        self.state.docs.append(str(doc_path))
        
        with open(doc_path, "w", encoding="utf-8") as f:
            f.write(doc_content)
        
        print(f"# Documentation saved: {doc_path}\n")
        print(f"# Repo-specific folder: {docs_dir}\n")
        log_step(self.state, "generate_docs", step_start)
        
        # Print performance summary
        total_time = sum(log['time_seconds'] for log in self.state.performance_log)
        print(f"\n# [PERFORMANCE SUMMARY]")
        print(f"# Total time: {total_time:.2f}s")
        for log in self.state.performance_log:
            print(f"#   - {log['step']}: {log['time_seconds']:.2f}s")
        
        return self.state.docs
