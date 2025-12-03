"""
Server startup script with extended timeout settings for long-running CrewAI tasks.
Run with: python run_server.py

This script configures Uvicorn with:
- timeout_keep_alive: 1800 seconds (30 minutes) - keeps connections alive for long requests
- timeout_graceful_shutdown: 1800 seconds (30 minutes) - waits for tasks to complete on shutdown
- Auto-detects available port: tries 8004, falls back to 8003
"""
import uvicorn
from uvicorn import Config, Server
import socket
import sys
import os

# Fix Unicode encoding on Windows
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    os.environ['PYTHONIOENCODING'] = 'utf-8'

def is_port_available(port: int) -> bool:
    """Check if a port is available for binding."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            s.bind(('0.0.0.0', port))
            return True
    except OSError:
        return False

def get_available_port() -> int:
    """Get an available port, trying 8004 first, then 8003."""
    for port in [8004, 8003]:
        if is_port_available(port):
            return port
    # If neither is available, try to find any free port
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('', 0))
        return s.getsockname()[1]

if __name__ == "__main__":
    # Find available port
    port = get_available_port()
    
    print("🚀 Starting FastAPI server with extended timeouts for long-running CrewAI tasks...")
    print("📊 Timeout settings:")
    print("   - timeout_keep_alive: 1800 seconds (30 minutes)")
    print("   - timeout_graceful_shutdown: 1800 seconds (30 minutes)")
    print(f"   - Port: {port} (auto-selected)")
    print("   - Host: 0.0.0.0")
    print("\n" + "="*60 + "\n")
    
    config = Config(
        app="main:app",
        host="0.0.0.0",
        port=port,
        timeout_keep_alive=1800,  # 30 minutes - keep connections alive for long requests
        timeout_graceful_shutdown=1800,  # 30 minutes - wait for tasks to complete on shutdown
        reload=False  # Disable reload for production stability
    )
    server = Server(config)
    server.run()

