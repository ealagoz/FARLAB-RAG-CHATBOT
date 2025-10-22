import React, {useState, useEffect} from "react";
import { listDocuments, type Document } from "../services/api";

const DocumentList: React.FC = () => {
    // State for storing the list of documents
    const [documents, setDocuments] = useState<Document[]>([]);

    // State for loading status
    const [isLoading, setIsLoading] = useState<boolean>(true);

    // State for any potential errors
    const [error, setError] = useState<string | null>(null);

    // useEffect hook to fetch data when the component first loads
    useEffect(() => {
        const fetchDocuments = async () => {
            try {
                setIsLoading(true);
                setError(null);
                const docs = await listDocuments();
                setDocuments(docs);
            } catch (err: any) {
                setError(err.message || 'Failed to fetch documents.')
            } finally {
                setIsLoading(false);
            }
        };
        fetchDocuments();
    }, []);

    // Render loading state
    if (isLoading) {
        return <div>Loading documents...</div>;
    }

    // Render error state
    if (error) {
        return <div style={{color: 'red'}}>Error: {error}</div>;
    }

    // Render the list of documents
    return (
        <div>
            <h2>Uploaded Documents</h2>
            {documents.length === 0 ? (
                <p>No documents uploaded yet.</p>
            ) : (
                <ul>
                    {documents.map((doc) => (
                        <li key={doc.id}>
                            {doc.filename} ({doc.total_chunks} chunks)
                        </li>
                    ))}
                </ul>
            )
            }
        </div>
    );
};
export default DocumentList;