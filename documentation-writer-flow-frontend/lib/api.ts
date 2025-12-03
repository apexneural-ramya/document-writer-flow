export const API_BASE = "http://localhost:8004";

export interface GenerateDocsResponse {
  success: boolean;
  documentation?: string;
  error?: string;
}

/**
 * Fetches data with a timeout using AbortController
 * 15-minute timeout for CrewAI long-running requests
 */
async function fetchWithTimeout(
  url: string,
  options: RequestInit = {},
  timeout: number = 15 * 60 * 1000
): Promise<Response> {
  const controller = new AbortController();
  const id = setTimeout(() => controller.abort(), timeout);

  try {
    const response = await fetch(url, {
      ...options,
      signal: controller.signal,
      cache: 'no-store', // Disable caching
      headers: {
        ...options.headers,
        'Cache-Control': 'no-cache, no-store, must-revalidate',
        'Pragma': 'no-cache',
        'Expires': '0',
      },
    });
    clearTimeout(id);
    return response;
  } catch (error) {
    clearTimeout(id);
    throw error;
  }
}

export async function generateDocs(
  repoUrl: string
): Promise<GenerateDocsResponse> {
  try {
    const response = await fetchWithTimeout(
      `${API_BASE}/generate-docs`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ repo_url: repoUrl }),
        cache: 'no-store', // Disable caching for POST requests
      },
      15 * 60 * 1000 // 15 minutes timeout
    );

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      let errorMessage = errorData.error || errorData.message;
      
      if (response.status === 404) {
        errorMessage = `Backend endpoint not found. Please verify:
- Backend server is running at ${API_BASE}
- Endpoint /generate-docs exists
- Backend is accessible from frontend`;
      } else {
        errorMessage = errorMessage || `HTTP error! status: ${response.status}`;
      }
      
      return {
        success: false,
        error: errorMessage,
      };
    }

    const data = await response.json();
    
    return {
      success: true,
      documentation: data.documentation || data.markdown || data.content || '',
    };
  } catch (error) {
    // Handle timeout and other errors gracefully
    if (error instanceof Error) {
      // Check if it's an AbortError (timeout)
      if (error.name === 'AbortError') {
        return {
          success: false,
          error: 'Request timeout: The documentation generation took longer than 15 minutes. Please try again.',
        };
      }
      // Handle network errors - provide more specific error messages
      if (error.message.includes('fetch') || error.message.includes('network') || error.message.includes('Failed to fetch')) {
        return {
          success: false,
          error: `Network error: Cannot connect to backend at ${API_BASE}/generate-docs. Please verify:
- Backend server is running on port 8004
- Backend is accessible at http://localhost:8004
- No firewall is blocking the connection`,
        };
      }
      // Generic error handling
      return {
        success: false,
        error: error.message || 'Failed to generate documentation. Please try again.',
      };
    }
    
    return {
      success: false,
      error: 'An unexpected error occurred. Please try again.',
    };
  }
}
