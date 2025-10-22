// frontend/src/components/DocumentUpload.tsx

import React, { useState } from "react";
import { uploadDocument } from "../services/api";
import './DocumentUpload.css';

const DocumentUpload: React.FC = () => {
    const [file, setFile] = useState<File | null>(null);
    const [uploading, setUploading] = useState(false);
    const [message, setMessage] = useState('');
    const [messageType, setMessageType] = useState<'success' | 'error'>('success');

    const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
        if (event.target.files && event.target.files[0]) {
            setFile(event.target.files[0]);
            setMessage('');
        }
    };

    const handleUpload = async () => {
        if (!file) {
            setMessage('Please select a file to upload.');
            setMessageType('error');
            return;
        }

        setUploading(true);
        setMessage('');

        try {
            await uploadDocument(file);
            setMessage('File uploaded successfully!');
            setMessageType('success');
            setFile(null);
            // Reset file input
            const fileInput = document.getElementById('file-input') as HTMLInputElement;
            if (fileInput) fileInput.value = '';
        } catch (error) {
            console.error(error);
            setMessage('Error uploading file. Please try again.');
            setMessageType('error');
        } finally {
            setUploading(false);
        }
    };

    return (
        <div className="document-upload">
            <h2>📄 Upload Document</h2>
            <div className="upload-area">
                <div className="file-input-wrapper">
                    <input 
                        id="file-input"
                        type="file"
                        onChange={handleFileChange}
                        accept=".txt,.pdf,.doc,.docx"
                    />
                    <label htmlFor="file-input" className="file-input-label">
                        📁 Choose File
                    </label>
                </div>
                {file && (
                    <div className="file-name">
                        {file.name}
                    </div>
                )}
                <button 
                    className="upload-button" 
                    onClick={handleUpload} 
                    disabled={uploading || !file}
                >
                    {uploading ? '⏳ Uploading...' : '⬆️ Upload'}
                </button>
            </div>
            {message && (
                <div className={`upload-message ${messageType}`}>
                    {message}
                </div>
            )}
        </div>
    );
};

export default DocumentUpload;
