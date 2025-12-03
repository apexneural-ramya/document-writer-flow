"""Script to run write_documentation function."""
# Apply compatibility patches first
import compat_patch

import sys
import re
from pathlib import Path

def clean_repo_url(url: str) -> str:
    """Extract base repository URL from GitHub URL with branch/path."""
    # Remove /tree/... paths from GitHub URL
    url = re.sub(r'/tree/[^/]+(/.*)?$', '', url)
    # Ensure it ends with .git or just remove trailing slash
    if not url.endswith('.git'):
        if url.endswith('/'):
            url = url[:-1]
        url = url + '.git'
    return url

if __name__ == "__main__":
    repo_url = "https://github.com/apexneuralecosystems/agentic-ai/tree/ShubamSahoo/starter_ai_agents/multimodal_ai_agent"
    
    # Clean the URL to get the base repository URL
    clean_url = clean_repo_url(repo_url)
    print(f"Original URL: {repo_url}")
    print(f"Cleaned URL: {clean_url}\n")
    
    # Import after URL processing
    from main import run_doc_flow
    
    try:
        result = run_doc_flow(clean_url)
        print(f"\n[SUCCESS] Documentation generated successfully!")
        print(f"[INFO] Files created: {len(result)}")
        for doc_file in result:
            print(f"   - {doc_file}")
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

