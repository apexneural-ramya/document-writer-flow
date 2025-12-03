"""Script to run write_documentation function using Python 3.12."""
import sys
import os
import re
import io

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    os.environ['PYTHONIOENCODING'] = 'utf-8'

if __name__ == "__main__":
    # Use the full URL with branch and subdirectory - the flow will handle it
    repo_url = "https://github.com/apexneuralecosystems/agentic-ai/tree/ShubamSahoo/starter_ai_agents/multimodal_ai_agent"
    
    print(f"Repository URL: {repo_url}")
    print(f"This will clone branch 'ShubamSahoo' and use subdirectory 'starter_ai_agents/multimodal_ai_agent'\n")
    
    # Import after URL processing - config.py will load .env automatically
    from main import run_doc_flow
    
    try:
        result = run_doc_flow(repo_url)
        print(f"\n[SUCCESS] Documentation generated successfully!")
        print(f"[INFO] Files created: {len(result)}")
        for doc_file in result:
            print(f"   - {doc_file}")
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

