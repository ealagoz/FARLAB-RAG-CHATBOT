// frontend/src/services/api.ts

// Get api base url
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

// --- API Types ---
// API types defining the shape of Document in database
export interface Document {
    id: string;
    filename: string;
    file_type: string;
    upload_date: string;
    total_chunks: number;
}

// Query response: chunks from LLM
export interface QueryResponse {
    answer: string;
    sources: {
        filename: string;
        number: number;
    }[];
}

/**
 * A helper function to handle standard fetch responses and errors
 * @param response the raw response object from a fetch call
 */
const handleResponse = async (response: Response) => {
    // If the response is not 'OK'(e.g. 404, 500), throw an error
    if (!response.ok) {
        const errorData = await response.json().catch(() => ({
            detail: response.statusText}))
        throw new Error(errorData.detail || 'An unknown API error occurred.')
    }
    // Otherwise, parse and return the JSON body
    return response.json();
};

// --- API Functions ---
/**
 * Fetches the list of all uploaded documents.
 */
export const listDocuments = async (): Promise<Document[]> => {
    const response = await fetch(`${API_BASE_URL}/documents`);
    return handleResponse(response);
};

/**
 * Uploads a new document file.
 * @param file The file to upload.
 */
export const uploadDocument = async (file:File): Promise<Document> => {
    const formData = new FormData();
    formData.append('file', file);

    const response = await fetch(`${API_BASE_URL}/upload`, {
        method: 'POST',
        body: formData,
        // Note: For FormData, the browser automatically sets the Content-Type
        // header with the correct boundary, no need here.
    });
    return handleResponse(response);
};

/**
 * Queries the LLM with a given query string.
 * @param query The query string to send to the LLM.
 * @param onMessage A callback function to handle incoming stream messages.
 */
export const queryLLM = async (query:string, onMessage: (data: QueryResponse) => void) : Promise<void> => {
    const response = await fetch(`${API_BASE_URL}/query`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({question: query}),
    });

    if (!response.body) {
        throw new Error('Response body is null');
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let buffer = '';

    while(true) {
        const {done, value} = await reader.read();
        if (done) {
            break;
        }
        buffer += decoder.decode(value, {stream: true});

        // Process server-sent events (SSE)
        const parts = buffer.split('\n\n');
        buffer = parts.pop() || ''; // Keep the last, possibly incomplete, part

        for (const part of parts) {
            if (part.startsWith('data: ')) {
                const dataStr = part.substring(6);
                try {
                    const data = JSON.parse(dataStr);
                    onMessage(data);
                } catch (error) {
                    console.error('Error parsing SSE data: ', error);
                }
            }
        }
    }
}
