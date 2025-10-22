// frontend/src/components/Chat.tsx

import React, { useState, useRef, useEffect } from 'react';
import { queryLLM, type QueryResponse } from '../services/api';
import './Chat.css';

interface Message {
    sender: 'user' | 'FarAI';
    text: string;
    sources?: {
        filename: string;
        number: number;
    }[];
}

interface SourceItem {
    filename: string;
    number: number;
}

const stripSourcesSection = (s: string) => s.replace(/\n?Sources:.*$/s, "");

const Chat: React.FC = () => {
    const [query, setQuery] = useState('');
    const [conversation, setConversation] = useState<Message[]>([]);
    const [loading, setLoading] = useState(false);
    const chatHistoryRef = useRef<HTMLDivElement>(null);

    useEffect(() => {
        if (chatHistoryRef.current) {
            chatHistoryRef.current.scrollTop = chatHistoryRef.current.scrollHeight;
        }
    }, [conversation]);

    const handleQueryChange = (event: React.ChangeEvent<HTMLInputElement>) => {
        setQuery(event.target.value);
    };

    const handleQuerySubmit = async (event: React.FormEvent) => {
        event.preventDefault();
        if (!query.trim()) return;

        const userMessage: Message = { sender: 'user', text: query};
        setConversation(prev => [...prev, userMessage]);
        setLoading(true);

        let fullResponse = '';

        try {
            await queryLLM(query, (data: QueryResponse) => {
            // accumulate delta tokens from server (strip any stray “Sources:” the model emits)
            const chunk = stripSourcesSection(data.answer || "");
            if (chunk) {
                fullResponse += chunk;
                setConversation(prev => {
                const last = prev[prev.length - 1];
                if (last?.sender === 'FarAI') return [...prev.slice(0, -1), { ...last, text: fullResponse }];
                return [...prev, { sender: 'FarAI', text: fullResponse }];
                });
            }

            // show sources only when they arrive in the final event
            if (Array.isArray(data.sources) && data.sources.length) {
                const formatted: SourceItem[] = data.sources.map((s: any, idx: number) => ({
                    filename: s?.filename || String(s),
                    number: s?.number ?? idx + 1
                }));
                setConversation(prev => {
                const last = prev[prev.length - 1];
                if (last?.sender === 'FarAI') return [...prev.slice(0, -1), { ...last, sources: formatted }];
                return [...prev, { sender: 'FarAI', text: fullResponse, sources: formatted }];
                });
            }
            });
        } catch (error) {
            console.error(error);
            const errorMessage: Message = { sender: 'FarAI', text: 'Sorry, something went wrong. '};
            setConversation(prev => [...prev, errorMessage]);
        } finally {
            setLoading(false);
            setQuery('');
        }
    };

    function renderMessageContent(text: string) {
        // Remove ^ before citations
        const cleanText = text.replace(/\^\[/g, '[');
        const parts = cleanText.split(/(\[\d+\])/g);
        return parts.map((part, index) => {
            const match = part.match(/\[(\d+)\]/);
            if (match) {
                const sourceNumber = parseInt(match[1], 10);
                return (
                    <sup key={index}>
                        <a href={`#source-${sourceNumber}`}>[{sourceNumber}]</a>
                    </sup>
                );
            }
            return part;
        });
    }

    return (
            <div className="chat-container">
                <div className="chat-history" ref={chatHistoryRef}>
                    {conversation.map((message, index) => (
                        <div key={index} className={`message ${message.sender}`}>
                            <div className="message-bubble">
                                <div className="message-sender">{message.sender}</div>
                                <div>{renderMessageContent(message.text)}</div>
                                {message.sources && message.sources.length > 0 && (
                                    <div className="sources">
                                        <small>Sources:</small>
                                        <ul>
                                        {message.sources.map((source) => (
                                            <li key={source.number} id={`source-${source.number}`}>
                                                <a href={`/path/to/your/documents/${source.filename}`} target=
    "_blank" rel="noopener noreferrer">
                                                    {source.number}. {source.filename}
                                                </a>
                                            </li>
                                        ))}
                                    </ul>
                                </div>
                            )}
                        </div>
                    </div>
                ))}
            </div>
            <form onSubmit={handleQuerySubmit} className="chat-input-form">
                <input
                    type="text"
                    value={query}
                    onChange={handleQueryChange}
                    placeholder="Ask about FARLAB"
                    disabled={loading}
                    className="chat-input"
                />
                <button type="submit" disabled={loading} className="chat-submit-button">
                    {loading ? 'Loading...' : 'Send'}
                </button>
            </form>
        </div>
    );
};

export default Chat;