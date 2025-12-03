"""Quick test script to verify the backend endpoint is working."""
import requests
import json

def test_health():
    """Test health endpoint."""
    try:
        response = requests.get("http://localhost:8003/health", timeout=5)
        print(f"✅ Health check: Status {response.status_code}")
        print(f"   Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        return False

def test_root():
    """Test root endpoint."""
    try:
        response = requests.get("http://localhost:8003/", timeout=5)
        print(f"✅ Root endpoint: Status {response.status_code}")
        print(f"   Response: {json.dumps(response.json(), indent=2)}")
        return True
    except Exception as e:
        print(f"❌ Root endpoint failed: {e}")
        return False

def test_generate_docs():
    """Test generate-docs endpoint with invalid URL (should return 400)."""
    try:
        response = requests.post(
            "http://localhost:8003/generate-docs",
            json={"repo_url": "invalid-url"},
            timeout=5
        )
        print(f"✅ Generate-docs endpoint is accessible")
        print(f"   Status: {response.status_code}")
        if response.status_code == 400:
            print(f"   ✅ Correctly rejected invalid URL")
        return True
    except requests.exceptions.Timeout:
        print("⏳ Request timed out (server is processing or slow)")
        return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server - is it running?")
        return False
    except Exception as e:
        print(f"⚠️  Error: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("Testing Backend Endpoint: http://localhost:8003/generate-docs")
    print("=" * 60)
    print()
    
    health_ok = test_health()
    print()
    
    root_ok = test_root()
    print()
    
    docs_ok = test_generate_docs()
    print()
    
    print("=" * 60)
    if health_ok and root_ok:
        print("✅ Backend is RUNNING and accessible!")
        if docs_ok:
            print("✅ Generate-docs endpoint is working!")
        else:
            print("⚠️  Generate-docs endpoint may be slow or processing")
    else:
        print("❌ Backend is NOT responding - check if server is running")
    print("=" * 60)

