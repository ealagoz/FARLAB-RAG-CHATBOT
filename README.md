# 🤖 FARLAB RAG Chatbot

<div align="center">

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Node](https://img.shields.io/badge/node-18+-green.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-00C7B7.svg)
![React](https://img.shields.io/badge/React-19+-61DAFB.svg)

**A private, local-first RAG (Retrieval Augmented Generation) chatbot that answers questions based solely on your personal documents.**

[Features](#-features) • [Demo](#-demo) • [Quick Start](#-quick-start) • [Tech Stack](#-tech-stack) • [Documentation](#-documentation)

</div>

---

## 📋 Overview

FARLAB RAG Chatbot is a **completely local** and **privacy-focused** application that allows you to upload your documents and ask questions about them using AI. Unlike cloud-based solutions, all your data stays on your machine—no internet required for operation.

### 📸 Screenshot

<div align="center">
  <img src=".github/screenshot.jpg" alt="FARLAB RAG Chatbot Interface" width="900">
  <p><em>Modern interface with document upload and chat functionality</em></p>
</div>

### 🎯 Key Highlights

- **🔒 100% Private**: All processing happens locally—your documents never leave your machine
- **💬 Intelligent Q&A**: Ask questions in natural language and get accurate answers with source citations
- **📄 Multiple Formats**: Supports `.txt`, `.pdf`, `.docx`, and `.md` files
- **⚡ Real-time Streaming**: See AI responses as they're generated
- **🎨 Modern UI**: Clean, responsive interface with gradient styling
- **🐳 Easy Setup**: Docker-based deployment with Docker Compose

---

## ✨ Features

### Document Management
- **Upload Documents**: Drag-and-drop or select files to upload
- **Automatic Processing**: Text extraction and intelligent chunking
- **Vector Embeddings**: Documents converted to semantic vectors for similarity search
- **List & Delete**: Manage your document library

### Question Answering
- **Natural Language Queries**: Ask questions in plain English
- **Context-Aware Responses**: AI uses only your documents to answer
- **Source Citations**: See which documents were used with inline citations
- **Streaming Responses**: Watch answers appear in real-time

### Privacy & Control
- **No Cloud Dependencies**: Everything runs on your machine
- **Local LLM**: Uses Ollama for local AI inference
- **PostgreSQL + pgvector**: Local database with vector similarity search
- **Open Source**: Full transparency and control over your data

---

## 🎬 Demo

### Upload Documents
```
1. Click "Choose File" or drag & drop
2. Upload .txt, .pdf, .docx, or .md files
3. Wait for processing (chunking + embedding generation)
4. Start asking questions!
```

### Ask Questions
```
User: "What is the main topic discussed in the document?"
AI: "Based on the documents, the main topic is... [1]"

Sources:
[1] your-document.pdf
```

---

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.10+
- Node.js 18+
- Ollama (for local LLM)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/farlab-rag-app.git
cd farlab-rag-app
```

2. **Install Ollama and pull a model**
```bash
# macOS
brew install ollama
ollama serve

# Pull a model (in a new terminal)
ollama pull llama2
```

3. **Start the database**
```bash
docker-compose up -d
```

4. **Set up the backend**
```bash
cd backend
cp .env.example .env
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

5. **Set up the frontend**
```bash
cd frontend
npm install
npm run dev
```

6. **Open your browser**
- Frontend: http://localhost:5173
- API Docs: http://localhost:8000/docs

---

## 🛠️ Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **PostgreSQL**: Robust relational database
- **pgvector**: Vector similarity search extension
- **sentence-transformers**: Text embedding generation
- **LangChain**: Document processing and chunking
- **Unstructured**: Multi-format file parsing

### Frontend
- **React 19**: Modern UI library
- **TypeScript**: Type-safe JavaScript
- **Vite**: Fast build tool and dev server
- **CSS3**: Custom styling with gradients

### AI/ML
- **Ollama**: Local LLM inference (Llama2, Mistral, etc.)
- **all-MiniLM-L6-v2**: Embedding model (384 dimensions)

### Infrastructure
- **Docker**: Containerized PostgreSQL
- **Docker Compose**: Multi-container orchestration

---

## 📊 Architecture

```
┌─────────────────────────────────────────────┐
│          Frontend (React + Vite)            │
│         http://localhost:5173               │
└──────────────────┬──────────────────────────┘
                   │ HTTP/REST
                   ▼
┌─────────────────────────────────────────────┐
│       Backend (FastAPI + Python)            │
│  ┌────────────────────────────────────┐    │
│  │  Document Processing Service        │    │
│  │  - File parsing & text extraction   │    │
│  │  - Chunking (LangChain)            │    │
│  │  - Embedding generation            │    │
│  └────────────────────────────────────┘    │
│  ┌────────────────────────────────────┐    │
│  │  RAG Query Service                  │    │
│  │  - Query embedding                  │    │
│  │  - Vector similarity search         │    │
│  │  - Context building                 │    │
│  │  - LLM prompt generation            │    │
│  └────────────────────────────────────┘    │
└──────────┬───────────────────┬──────────────┘
           │                   │
           │ SQL/pgvector      │ HTTP
           ▼                   ▼
┌──────────────────┐  ┌────────────────┐
│   PostgreSQL     │  │  Ollama LLM    │
│   + pgvector     │  │   (Local)      │
└──────────────────┘  └────────────────┘
```

---

## 📁 Project Structure

```
farlab-rag-app/
├── backend/              # FastAPI application
│   ├── app/
│   │   ├── api/         # REST endpoints
│   │   ├── services/    # Business logic
│   │   ├── models/      # Data models
│   │   └── utils/       # Utilities
│   ├── requirements.txt
│   └── .env.example
├── frontend/             # React application
│   ├── src/
│   │   ├── components/  # UI components
│   │   └── services/    # API client
│   └── package.json
├── database/
│   └── init.sql         # Database schema
├── docker-compose.yml   # PostgreSQL setup
└── README.md
```

---

## 📖 Documentation

- **[SETUP_GUIDE.md](SETUP_GUIDE.md)**: Detailed setup instructions with troubleshooting
- **[QUICK_START.md](QUICK_START.md)**: Essential commands to get running fast
- **[FILES_CREATED.md](FILES_CREATED.md)**: Documentation of all components

---

## ⚙️ Configuration

Key settings in `backend/.env`:

```bash
# Database
DATABASE_URL=postgresql://raguser:ragpassword@localhost:5432/ragdb

# Embedding Model
EMBEDDING_MODEL=all-MiniLM-L6-v2  # 384 dimensions
EMBEDDING_DIMENSIONS=384

# LLM
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama2

# RAG Settings
CHUNK_SIZE=512                    # Characters per chunk
CHUNK_OVERLAP=50                  # Overlap between chunks
TOP_K_RESULTS=5                   # Number of chunks to retrieve
SIMILARITY_THRESHOLD=0.7          # Minimum similarity score
```

---

## 🔧 API Endpoints

### Document Management
- `POST /upload` - Upload a document
- `GET /documents` - List all documents
- `GET /documents/{id}` - Get document details
- `DELETE /documents/{id}` - Delete a document

### Query
- `POST /query` - Ask a question (returns streaming response)

Full API documentation available at http://localhost:8000/docs

---

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test

# Type checking
cd frontend
npm run typecheck
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **[pgvector](https://github.com/pgvector/pgvector)** - Efficient vector similarity search
- **[LangChain](https://github.com/langchain-ai/langchain)** - Document processing framework
- **[Ollama](https://ollama.ai/)** - Local LLM inference
- **[sentence-transformers](https://www.sbert.net/)** - High-quality embeddings
- **[FastAPI](https://fastapi.tiangolo.com/)** - Modern Python web framework
- **[React](https://react.dev/)** - UI library

---

## 🐛 Troubleshooting

### Database won't start
```bash
docker-compose logs postgres
docker-compose restart postgres
```

### Ollama not responding
```bash
ollama list
pkill ollama && ollama serve
```

### Frontend connection errors
- Check `frontend/.env` has `VITE_API_BASE_URL=http://localhost:8000`
- Verify backend is running on port 8000

For more help, see [SETUP_GUIDE.md](SETUP_GUIDE.md)

---

## 📧 Contact

For questions or issues, please open an issue on GitHub.

---

<div align="center">

**Built with ❤️ for privacy and local control**

⭐ Star this repo if you find it useful!

</div>
