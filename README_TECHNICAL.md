# Personal Document RAG Chatbot

A standalone, web-free RAG (Retrieval Augmented Generation) chatbot that answers questions based solely on your personal documents. All components run locally for complete privacy and control.

## 🎯 Project Overview

This application allows you to:
- Upload personal documents (.txt, .pdf, .docx)
- Ask questions about document content
- Get AI-powered answers based **only** on your uploaded documents
- Run everything locally (no cloud dependencies)

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     Frontend                             │
│                  (React + Vite)                          │
└────────────────────┬────────────────────────────────────┘
                     │ HTTP/REST
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Python FastAPI Backend                      │
│  ┌─────────────────────────────────────────────────┐   │
│  │ Document Processing Service                      │   │
│  │ - File parsing (.docx, .txt, .pdf)              │   │
│  │ - Text chunking (LangChain)                     │   │
│  │ - Embedding generation (sentence-transformers)   │   │
│  └─────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────┐   │
│  │ RAG Query Service                                │   │
│  │ - Query embedding                                │   │
│  │ - Vector similarity search                       │   │
│  │ - Prompt construction                            │   │
│  │ - LLM streaming response                         │   │
│  └─────────────────────────────────────────────────┘   │
└────────┬────────────────────────────────┬───────────────┘
         │                                │
         │ Direct SQL/pgvector           │ HTTP
         │                                │
         ▼                                ▼
┌──────────────────────┐        ┌────────────────┐
│   PostgreSQL         │        │   Ollama LLM   │
│   + pgvector         │        │   (Local)      │
└──────────────────────┘        └────────────────┘
```

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Frontend** | React + TypeScript + Vite | Modern, fast UI |
| **Backend** | Python + FastAPI | Business logic, RAG pipeline |
| **Database** | PostgreSQL + pgvector | Vector embeddings storage |
| **LLM** | Ollama (local) | Answer generation |
| **Embeddings** | sentence-transformers | Text-to-vector conversion |
| **Document Processing** | LangChain + Unstructured | Parse and chunk documents |
| **Containerization** | Docker + Docker Compose | Simplified setup |

## 📁 Project Structure

```
farlab_rag_app/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                    # FastAPI app entry
│   │   ├── config.py                  # Environment config
│   │   ├── database.py                # DB connection pool
│   │   ├── models.py                  # Pydantic models
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── document_processor.py  # File parsing & chunking
│   │   │   ├── embedding_service.py   # Embedding generation
│   │   │   ├── rag_service.py         # RAG pipeline
│   │   │   └── llm_service.py         # Ollama integration
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── upload.py              # Upload endpoints
│   │   │   ├── query.py               # Query endpoints
│   │   │   └── documents.py           # Document management
│   │   └── utils/
│   │       ├── __init__.py
│   │       ├── chunking.py            # Chunking strategies
│   │       └── prompts.py             # Prompt templates
│   ├── tests/
│   ├── requirements.txt
│   ├── .env.example
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── FileUpload.tsx
│   │   │   ├── ChatWindow.tsx
│   │   │   ├── MessageList.tsx
│   │   │   └── DocumentList.tsx
│   │   ├── services/
│   │   │   └── api.ts
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── package.json
│   └── vite.config.ts
├── database/
│   └── init.sql                       # Database schema
├── source_documents/                   # Your documents go here
├── docker-compose.yml
└── README.md
```

## 🗄️ Database Schema

The application uses two main tables:

### `documents` - Document metadata
```sql
CREATE TABLE documents (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    filename TEXT NOT NULL,
    file_type TEXT NOT NULL,
    upload_date TIMESTAMP DEFAULT NOW(),
    total_chunks INTEGER DEFAULT 0,
    metadata JSONB DEFAULT '{}'::jsonb
);
```

### `document_chunks` - Text chunks with embeddings
```sql
CREATE TABLE document_chunks (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    document_id UUID REFERENCES documents(id) ON DELETE CASCADE,
    chunk_index INTEGER NOT NULL,
    content TEXT NOT NULL,
    embedding VECTOR(384),  -- Dimension for all-MiniLM-L6-v2
    token_count INTEGER,
    created_at TIMESTAMP DEFAULT NOW(),
    UNIQUE(document_id, chunk_index)
);
```

### Vector Similarity Search Function
```sql
CREATE OR REPLACE FUNCTION match_documents(
    query_embedding VECTOR(384),
    match_threshold FLOAT DEFAULT 0.7,
    match_count INT DEFAULT 5
)
RETURNS TABLE (
    chunk_id UUID,
    document_id UUID,
    filename TEXT,
    content TEXT,
    similarity FLOAT,
    chunk_index INTEGER
)
```

## 🚀 Getting Started

### Prerequisites

1. **Docker & Docker Compose** - For PostgreSQL database
2. **Python 3.10+** - For backend
3. **Node.js 18+** - For frontend
4. **Ollama** - For local LLM

### Step 1: Install Ollama

```bash
# macOS
brew install ollama

# Start Ollama service
ollama serve

# Pull a model (in a new terminal)
ollama pull llama2
# or
ollama pull mistral
```

### Step 2: Set Up Database

```bash
# Start PostgreSQL with pgvector
docker-compose up -d postgres

# Verify it's running
docker-compose ps
```

### Step 3: Set Up Backend

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your configuration

# Run backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Step 4: Set Up Frontend

```bash
# Navigate to frontend directory (in a new terminal)
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

### Step 5: Access the Application

Open your browser and navigate to:
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## 📝 Data Flow

### 1. Document Upload Flow

```
User uploads file
    ↓
Frontend sends to /api/upload
    ↓
Backend processes file:
    → Extract text (based on file type)
    → Split into chunks (RecursiveCharacterTextSplitter)
    → Generate embeddings (sentence-transformers)
    → Store in PostgreSQL (single transaction)
    ↓
Return document ID and success status
```

### 2. Query Flow

```
User asks question
    ↓
Frontend sends to /api/query
    ↓
Backend processes query:
    → Generate query embedding
    → Search similar chunks (pgvector cosine similarity)
    → Retrieve top-k relevant chunks
    → Build context from chunks
    → Create prompt with context + question
    → Send to Ollama LLM
    → Stream response back
    ↓
Frontend displays streamed answer
```

## 🔧 Configuration

### Backend Environment Variables (.env)

```bash
# Database
DATABASE_URL=postgresql://raguser:ragpassword@localhost:5432/ragdb

# Embedding Model
EMBEDDING_MODEL=all-MiniLM-L6-v2  # 384 dimensions
# EMBEDDING_MODEL=all-mpnet-base-v2  # 768 dimensions (better quality)

# LLM
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama2

# RAG Settings
CHUNK_SIZE=512
CHUNK_OVERLAP=50
TOP_K_RESULTS=5
SIMILARITY_THRESHOLD=0.7

# API
API_HOST=0.0.0.0
API_PORT=8000
```

### Docker Compose Configuration

```yaml
version: '3.8'

services:
  postgres:
    image: pgvector/pgvector:pg16
    environment:
      POSTGRES_USER: raguser
      POSTGRES_PASSWORD: ragpassword
      POSTGRES_DB: ragdb
    volumes:
      - ./database/init.sql:/docker-entrypoint-initdb.d/init.sql
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U raguser"]
      interval: 5s
      timeout: 5s
      retries: 5

volumes:
  postgres_data:
```

## 📚 API Endpoints

### Document Management

#### Upload Document
```http
POST /api/upload
Content-Type: multipart/form-data

Body: file (binary)
Response: { "document_id": "uuid", "filename": "example.pdf", "total_chunks": 25 }
```

#### List Documents
```http
GET /api/documents
Response: [
  {
    "id": "uuid",
    "filename": "example.pdf",
    "file_type": "pdf",
    "upload_date": "2025-10-14T10:00:00",
    "total_chunks": 25
  }
]
```

#### Delete Document
```http
DELETE /api/documents/{document_id}
Response: { "message": "Document deleted successfully" }
```

### Query

#### Ask Question
```http
POST /api/query
Content-Type: application/json

Body: { "question": "What is the main topic?" }
Response: Server-Sent Events stream of answer tokens
```

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest tests/

# Frontend tests
cd frontend
npm test
```

## 🎯 Key Features

### ✅ Implemented
- [x] Local document upload (.txt, .pdf, .docx)
- [x] Vector embedding generation
- [x] Semantic similarity search
- [x] RAG-based question answering
- [x] Streaming LLM responses
- [x] Document management (list, delete)
- [x] Standalone operation (no internet required)

### 🔄 Future Enhancements
- [ ] Multiple document selection for queries
- [ ] Conversation history/memory
- [ ] Document preview
- [ ] Advanced chunking strategies (semantic, hierarchical)
- [ ] Citation tracking (show which chunks were used)
- [ ] Export conversation history
- [ ] Multi-user support with authentication

## 🔐 Privacy & Security

- **All data stays local** - No cloud services
- **No external API calls** - Except for locally hosted Ollama
- **Database encryption** - Can be enabled in PostgreSQL
- **File validation** - Only allowed file types are processed
- **Sandboxed execution** - Docker containers for isolation

## 🐛 Troubleshooting

### PostgreSQL Connection Issues
```bash
# Check if PostgreSQL is running
docker-compose ps

# View logs
docker-compose logs postgres

# Restart container
docker-compose restart postgres
```

### Ollama Not Responding
```bash
# Check Ollama status
ollama list

# Restart Ollama
pkill ollama
ollama serve
```

### Embedding Model Download
```bash
# Models are auto-downloaded on first use
# Manual download (optional):
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"
```

### Frontend Won't Connect to Backend
```bash
# Check CORS settings in backend/app/main.py
# Verify API_URL in frontend/src/services/api.ts
```

## 📖 Usage Tips

1. **Best Document Types**: Plain text, PDF with extractable text, DOCX
2. **Chunk Size**: Default 512 tokens works well for most documents
3. **Model Selection**: 
   - `llama2` - Balanced (7B parameters)
   - `mistral` - Fast and efficient (7B parameters)
   - `llama2:13b` - Better quality (13B parameters, slower)
4. **Query Tips**: Ask specific questions referencing document content
5. **Performance**: First query may be slow (model loading), subsequent queries are faster

## 🤝 Contributing

This is a personal project, but suggestions are welcome! Please open an issue to discuss proposed changes.

## 📄 License

MIT License - Feel free to use for personal or commercial projects.

## 🙏 Acknowledgments

- **pgvector** - Efficient vector similarity search in PostgreSQL
- **LangChain** - Document processing and chunking
- **Ollama** - Local LLM inference
- **sentence-transformers** - High-quality embeddings
- **FastAPI** - Modern Python web framework
- **React + Vite** - Fast frontend development

---

**Last Updated**: October 14, 2025  
**Version**: 1.0.0  
**Status**: Development

For questions or issues, please refer to the troubleshooting section or check the API documentation at `http://localhost:8000/docs`.
