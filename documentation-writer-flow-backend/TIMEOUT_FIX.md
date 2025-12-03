# Fixing the 500 Timeout Error

## Problem
The documentation generation works, but the frontend times out because the process takes 5-15 minutes.

## Solutions

### Option 1: Increase Frontend Timeout (Quick Fix)

In your frontend code (where you call the API), increase the timeout:

**JavaScript/TypeScript:**
```javascript
// Using fetch with increased timeout
const controller = new AbortController();
const timeoutId = setTimeout(() => controller.abort(), 600000); // 10 minutes

fetch('http://localhost:8003/generate-docs', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ repo_url: repoUrl }),
  signal: controller.signal
})
  .then(response => response.json())
  .then(data => {
    clearTimeout(timeoutId);
    // Handle success
  })
  .catch(error => {
    clearTimeout(timeoutId);
    // Handle error
  });
```

**Axios:**
```javascript
axios.post('http://localhost:8003/generate-docs', 
  { repo_url: repoUrl },
  { timeout: 600000 } // 10 minutes in milliseconds
);
```

### Option 2: Background Processing with Status Polling (Better)

This would require:
1. Starting the job in background
2. Returning a job ID immediately
3. Polling a status endpoint to check progress
4. Fetching results when complete

### Option 3: Streaming/SSE (Advanced)

Use Server-Sent Events to stream progress updates in real-time.

## Current Status

✅ Backend is working correctly
✅ Documentation is being generated successfully  
⚠️ Frontend timeout needs to be increased

## Recommended Action

**For now:** Increase your frontend timeout to at least 10 minutes (600,000 ms).

**Later:** Consider implementing Option 2 (background jobs) for better UX.

