"""Generate documentation for QR-Code_generator repository."""
import sys
import io

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

if __name__ == "__main__":
    repo_url = "https://github.com/thevkrant/QR-Code_generator"
    
    print(f"🚀 Generating documentation for: {repo_url}\n")
    
    from main import run_documentation_pipeline
    
    try:
        # Use optimized flow - it has fallback mechanisms if LM Studio fails
        markdown = run_documentation_pipeline(repo_url, optimized=True)
        
        print(f"\n✅ Documentation generated successfully!")
        print(f"📄 Length: {len(markdown)} characters")
        print(f"📁 Saved to: docs/QR-Code_generator/documentation.mdx\n")
        
        # Show preview
        print("📋 Preview (first 800 characters):")
        print("=" * 70)
        print(markdown[:800])
        if len(markdown) > 800:
            print("...")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

