"""Simple server status check."""
import requests
import sys

print("=" * 60)
print("Checking Backend Server Status")
print("=" * 60)
print()

try:
    response = requests.get("http://localhost:8003/health", timeout=3)
    print("OK: Server is RUNNING!")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    print()
    print("=" * 60)
    print("Backend URL is WORKING: http://localhost:8003/generate-docs")
    print("=" * 60)
    sys.exit(0)
except requests.exceptions.Timeout:
    print("ERROR: Server is NOT responding (timeout)")
    print()
    print("The server might be:")
    print("  1. Not running")
    print("  2. Hung/crashed")
    print("  3. Still starting up")
    print()
    print("Solution: Restart the server")
    print("  python run_server.py")
    sys.exit(1)
except requests.exceptions.ConnectionError:
    print("ERROR: Cannot connect to server")
    print()
    print("The server is NOT running.")
    print()
    print("Start the server with:")
    print("  python run_server.py")
    sys.exit(1)
except Exception as e:
    print(f"ERROR: {e}")
    sys.exit(1)

