"""
MCP Server for documentation generation workflow.
Provides SSE endpoint for Cursor IDE integration.
"""
# Apply compatibility patches first
import compat_patch

from pathlib import Path
from mcp.server.fastmcp import FastMCP
from main import run_doc_flow

# Create FastMCP instance
mcp = FastMCP("doc-writer")

@mcp.tool()
def write_documentation(repo_url: str) -> str:
    """
    Generates documentation for the given GitHub repository URL using hybrid local/cloud LLM workflow.
    Uses LM Studio (local) for analysis and planning, OpenAI (cloud) for final writing.
    
    Args:
        repo_url (str): The URL of the GitHub repository (e.g., https://github.com/user/repo)
    
    Returns:
        str: Success message with details about generated documentation
    """
    try:
        if not repo_url.startswith(("http://", "https://")):
            raise ValueError("Invalid repository URL format. Must start with http:// or https://")
        
        print(f"Starting documentation generation for: {repo_url}")
        result = run_doc_flow(repo_url)
        
        if result:
            files_list = "\n".join([f"  - {f}" for f in result])
            return f"✅ Successfully generated documentation for {repo_url}\n\n📁 Generated files:\n{files_list}"
        else:
            return f"⚠️ Documentation generation completed but no files were created for {repo_url}"
    
    except ConnectionError as e:
        return f"❌ Connection Error: {str(e)}\n\nPlease ensure:\n1. LM Studio is running\n2. DeepSeek-R1-1.5B model is loaded in LM Studio\n3. LM Studio API is enabled on port 1234"
    
    except ValueError as e:
        return f"❌ Configuration Error: {str(e)}\n\nPlease check your configuration and environment variables."
    
    except Exception as e:
        return f"❌ Failed to generate documentation for {repo_url}\n\nError: {str(e)}\n\nPlease check:\n1. Repository URL is valid and accessible\n2. LM Studio is running\n3. OpenAI API key is set (OPENAI_API_KEY environment variable)\n4. All dependencies are installed"

@mcp.tool()
def list_docs() -> str:
    """
    Lists all generated documentation files.
    
    Args: None
    
    Returns:
        str: Formatted list of generated documentation files
    """
    docs_dir = Path("docs")
    if not docs_dir.exists():
        return "No documentation files found. Run write_documentation first."
    
    doc_files = list(docs_dir.glob("*.mdx")) + list(docs_dir.glob("*.md"))
    
    if not doc_files:
        return "No documentation files found in docs/ directory."
    
    output_lines = ["📚 Generated documentation files:\n"]
    for doc_file in sorted(doc_files):
        output_lines.append(f"  - docs/{doc_file.name}")
    
    return "\n".join(output_lines)

@mcp.tool()
def view_content(file_path: str) -> str:
    """
    Displays the content of a generated documentation file.
    
    Args:
        file_path (str): Relative path to the documentation file (e.g., 'docs/overview.mdx')
    
    Returns:
        str: Content of the file or error message
    """
    try:
        # Security: Only allow files in docs/ directory
        if not file_path.startswith("docs/") or "../" in file_path:
            raise ValueError("Invalid file path. Only files in docs/ directory are accessible.")
        
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"File {file_path} not found")
        
        if not path.is_file():
            raise ValueError(f"Path {file_path} is not a file")
        
        if path.suffix not in {".mdx", ".md"}:
            raise ValueError("Only documentation files (.mdx/.md) can be viewed")
        
        content = path.read_text(encoding="utf-8")
        return f"📄 Content of {file_path}:\n\n{content}"
        
    except FileNotFoundError as e:
        return f"❌ {str(e)}"
    except ValueError as e:
        return f"❌ {str(e)}"
    except Exception as e:
        return f"❌ Failed to view documentation: {str(e)}"

# Run the server
if __name__ == "__main__":
    print("🚀 Starting Documentation Writer MCP Server...")
    print("📡 Server will be available at http://127.0.0.1:8003/sse")
    print("🔌 Connect this server in Cursor MCP settings\n")
    mcp.run(transport='sse')
