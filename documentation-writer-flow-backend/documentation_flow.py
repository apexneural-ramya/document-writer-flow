"""
Documentation generation flow using hybrid local/cloud LLM approach.
Full 5-agent architecture with 7 workflow steps.
"""
import subprocess
from shutil import rmtree
from typing import List
from pathlib import Path
from pydantic import BaseModel
from crewai.flow.flow import Flow, listen, start
from config import WORKDIR, DOCS_DIR
from crew import (
    create_analyze_codebase_crew,
    create_embeddings_crew,
    create_planning_crew,
    create_documentation_crew,
    create_quality_crew
)
from utils import remove_readonly

class DocumentationState(BaseModel):
    """State for the documentation flow."""
    project_url: str = ""
    repo_path: Path = WORKDIR
    repo_name: str = ""  # Repository name for folder organization
    branch: str = ""
    subdirectory: str = ""
    docs: List[str] = []
    analysis_result: str = ""  # Output from analyze_codebase step
    embeddings_result: str = ""  # Output from create_embeddings step
    plan_result: dict = {}  # Output from plan_documentation step
    documentation_content: str = ""  # Output from write_documentation step
    quality_check_result: str = ""  # Output from quality_check step

class CreateDocumentationFlow(Flow[DocumentationState]):
    """Flow for creating documentation using hybrid LLM approach with 7 steps."""
    
    @start()
    def clone_repo(self):
        """Step 1: Clone the repository, handling branch and subdirectory paths."""
        import re
        print(f"# [Step 1] Cloning repository: {self.state.project_url}\n")
        
        # Parse URL to extract base repo, branch, and subdirectory
        url = self.state.project_url
        
        # Pattern: https://github.com/user/repo/tree/branch/path/to/dir
        tree_match = re.search(r'/tree/([^/]+)(/.*)?$', url)
        if tree_match:
            self.state.branch = tree_match.group(1)
            subdir_path = tree_match.group(2) or ""
            if subdir_path.startswith('/'):
                subdir_path = subdir_path[1:]
            self.state.subdirectory = subdir_path
            # Remove /tree/... part to get base repo URL
            base_url = re.sub(r'/tree/.*$', '', url)
        else:
            # No branch specified, use default
            self.state.branch = ""
            self.state.subdirectory = ""
            base_url = url
        
        # Convert to .git URL if needed
        if not base_url.endswith('.git'):
            if base_url.endswith('/'):
                base_url = base_url[:-1]
            base_url = base_url + '.git'
        
        # Extract repo name from URL
        repo_name = base_url.split("/")[-1].replace(".git", "")
        self.state.repo_name = repo_name  # Store repo name for docs folder
        self.state.repo_path = Path(f"{WORKDIR}/{repo_name}")
        
        # Check if directory exists and remove it
        if self.state.repo_path.exists():
            print(f"# Repository directory already exists at {self.state.repo_path}\n")
            rmtree(self.state.repo_path, onexc=remove_readonly)
            print("# Removed existing directory\n")
        
        # Clone the repository
        clone_cmd = ["git", "clone"]
        if self.state.branch:
            clone_cmd.extend(["--branch", self.state.branch, "--single-branch"])
            print(f"# Cloning branch: {self.state.branch}\n")
        clone_cmd.extend([base_url, str(self.state.repo_path)])
        
        try:
            result = subprocess.run(clone_cmd, check=True, capture_output=True, text=True, timeout=300)
        except subprocess.TimeoutExpired:
            print(f"# Warning: Git clone timed out, checking if directory exists...\n")
            if self.state.repo_path.exists() and any(self.state.repo_path.iterdir()):
                print(f"# Directory exists with content, continuing...\n")
            else:
                raise RuntimeError(f"Git clone timed out and directory {self.state.repo_path} is empty or doesn't exist")
        except subprocess.CalledProcessError as e:
            # Check if directory exists with content (partial clone or existing directory)
            if self.state.repo_path.exists() and any(self.state.repo_path.iterdir()):
                print(f"# Warning: Git clone returned error (exit {e.returncode}), but directory exists with content.\n")
                print(f"# Continuing with existing directory: {self.state.repo_path}\n")
                # Don't raise - continue with existing directory
            else:
                # Only raise if directory doesn't exist or is empty
                error_msg = e.stderr if e.stderr else e.stdout if e.stdout else f"Exit code {e.returncode}"
                print(f"# Error: Git clone failed - {error_msg}\n")
                raise RuntimeError(f"Git clone failed: {error_msg}")
        
        # Update repo_path to subdirectory if specified
        if self.state.subdirectory:
            subdir_path = self.state.repo_path / self.state.subdirectory
            if subdir_path.exists():
                print(f"# Using subdirectory: {self.state.subdirectory}\n")
                self.state.repo_path = subdir_path
            else:
                print(f"# Warning: Subdirectory {self.state.subdirectory} not found, using repository root\n")
        
        print("# Repository cloned successfully\n")
        return self.state
    
    @listen(clone_repo)
    def analyze_codebase(self):
        """Step 2: Analyze codebase using LOCAL LLM (LM Studio)."""
        print(f"# [Step 2] Analyzing codebase: {self.state.repo_path}\n")
        
        analysis_crew = create_analyze_codebase_crew()
        result = analysis_crew.kickoff(
            inputs={'repo_path': str(self.state.repo_path)}
        )
        
        self.state.analysis_result = result.raw if hasattr(result, 'raw') else str(result)
        print("# Codebase analysis completed\n")
        return self.state
    
    @listen(analyze_codebase)
    def create_embeddings(self):
        """Step 3: Create embeddings and semantic search using LOCAL LLM (LM Studio)."""
        print(f"# [Step 3] Creating embeddings and semantic search: {self.state.repo_path}\n")
        
        embeddings_crew = create_embeddings_crew()
        result = embeddings_crew.kickoff(
            inputs={
                'repo_path': str(self.state.repo_path),
                'analysis': self.state.analysis_result
            }
        )
        
        self.state.embeddings_result = result.raw if hasattr(result, 'raw') else str(result)
        print("# Embeddings creation completed\n")
        return self.state
    
    @listen(create_embeddings)
    def plan_documentation(self):
        """Step 4: Plan documentation using LOCAL LLM (LM Studio)."""
        print(f"# [Step 4] Planning documentation for: {self.state.repo_path}\n")
        
        planning_crew = create_planning_crew()
        result = planning_crew.kickoff(
            inputs={
                'repo_path': str(self.state.repo_path),
                'analysis': self.state.analysis_result,
                'embeddings': self.state.embeddings_result
            }
        )
        
        # Extract plan from result
        if hasattr(result, 'pydantic') and result.pydantic:
            plan = result.pydantic
            self.state.plan_result = {
                'overview': plan.overview,
                'docs': [
                    {
                        'title': doc.title,
                        'description': doc.description,
                        'prerequisites': doc.prerequisites,
                        'examples': doc.examples,
                        'goal': doc.goal
                    }
                    for doc in plan.docs
                ]
            }
        else:
            # Fallback: parse from raw output
            self.state.plan_result = {'overview': result.raw if hasattr(result, 'raw') else str(result), 'docs': []}
        
        print(f"# Documentation plan created with {len(self.state.plan_result.get('docs', []))} sections\n")
        return self.state
    
    @listen(plan_documentation)
    def write_documentation(self):
        """Step 5: Write documentation using CLOUD LLM (OpenAI)."""
        print(f"# [Step 5] Writing documentation for: {self.state.repo_path}\n")
        
        docs_list = self.state.plan_result.get('docs', [])
        
        if not docs_list:
            print("# No documentation sections planned. Creating default overview.\n")
            docs_list = [{
                'title': 'Overview',
                'description': 'Project overview and introduction',
                'prerequisites': 'None',
                'examples': [],
                'goal': 'Provide an overview of the project'
            }]
        
        # Combine all documentation sections into one final document
        all_docs_content = []
        
        for doc_item in docs_list:
            print(f"# Creating documentation for: {doc_item.get('title', 'Section')}\n")
            
            # Write final documentation using CLOUD LLM
            doc_crew = create_documentation_crew(doc_item)
            result = doc_crew.kickoff(inputs={
                'repo_path': str(self.state.repo_path),
                'overview': self.state.plan_result.get('overview', ''),
                'title': doc_item.get('title', ''),
                'description': doc_item.get('description', ''),
                'prerequisites': doc_item.get('prerequisites', ''),
                'examples': '\n'.join(doc_item.get('examples', [])),
                'goal': doc_item.get('goal', '')
            })
            
            doc_content = result.raw if hasattr(result, 'raw') else str(result)
            all_docs_content.append(doc_content)
            print(f"# Documentation section completed: {doc_item.get('title', 'Section')}\n")
        
        # Combine all documentation
        self.state.documentation_content = "\n\n---\n\n".join(all_docs_content)
        print(f"# Documentation writing completed\n")
        return self.state
    
    @listen(write_documentation)
    def quality_check(self):
        """Step 6: Quality check documentation using LOCAL LLM (LM Studio)."""
        print(f"# [Step 6] Quality checking documentation\n")
        
        quality_crew = create_quality_crew(self.state.documentation_content)
        result = quality_crew.kickoff()
        
        self.state.quality_check_result = result.raw if hasattr(result, 'raw') else str(result)
        print("# Quality check completed\n")
        return self.state
    
    @listen(quality_check)
    def save_files(self):
        """Step 7: Save documentation files in repo-specific folder."""
        print(f"# [Step 7] Saving documentation files\n")
        
        # Create safe folder name
        repo_name = self.state.repo_name or "unknown_repo"
        safe_repo_name = "".join(c if c.isalnum() or c in ('-', '_') else '_' for c in repo_name)
        
        # Create repo-specific docs folder
        docs_dir = Path(DOCS_DIR) / safe_repo_name
        docs_dir.mkdir(parents=True, exist_ok=True)
        
        # Save files as specified
        files_to_save = {
            "SUMMARY.md": self.state.analysis_result,
            "STRUCTURE.md": self.state.plan_result.get('overview', ''),
            "COMPONENTS.md": self.state.embeddings_result,
            "FINAL_DOCUMENTATION.md": self.state.documentation_content
        }
        
        for filename, content in files_to_save.items():
            if content:
                doc_path = docs_dir / filename
                self.state.docs.append(str(doc_path))
                
                with open(doc_path, "w", encoding="utf-8") as f:
                    f.write(content)
                
                print(f"# Saved: {filename}\n")
        
        # Also save plan.json for reference
        import json
        plan_path = docs_dir / "plan.json"
        with open(plan_path, "w", encoding="utf-8") as f:
            json.dump(self.state.plan_result, f, indent=2)
        
        print(f"# All documentation files saved to: {docs_dir}\n")
        print(f"# Documentation creation completed: {len(self.state.docs)} files created\n")
        
        return self.state.docs
