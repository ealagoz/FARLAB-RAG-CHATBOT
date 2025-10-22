# FARLAB RAG Application - Setup Guide

This guide will walk you through setting up the complete RAG application from scratch.

## Prerequisites

- **Docker & Docker Compose**: For PostgreSQL database
- **Python 3.10+**: For backend
- **Node.js 18+**: For frontend
- **Ollama**: For local LLM inference

## Step 1: Install Ollama

### macOS
```bash
brew install ollama

# Start Ollama service
ollama serve
```

### In a new terminal, pull a model
```bash
# Choose one of these models
ollama pull llama2        # Recommended: balanced performance
ollama pull mistral       # Alternative: fast and efficient
ollama pull llama2:13b    # Better quality but slower
```

## Step 2: Set Up Database

### Start PostgreSQL with pgvector
```bash
cd /Users/jaz/farlab_rag_app

# Start the database
docker-compose up -d

# Verify it's running
docker-compose ps

# Check logs
docker-compose logs postgres
```

### Test database connection
```bash
# Connect to the database
docker exec -it farlab_rag_postgres psql -U raguser -d ragdb

# Inside psql, run:
\dt  # List tables
\dx  # List extensions (should show uuid-ossp and vector)
\q   # Quit
```

## Step 3: Set Up Backend

### Create virtual environment
```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # On macOS/Linux
# venv\Scripts\activate   # On Windows
```

### Install dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Configure environment
```bash
# Copy example environment file
cp .env.example .env

# Edit .env if needed (defaults should work)
# nano .env
```

### Test backend setup
```bash
# Run the backend server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

Visit http://localhost:8000/docs to see the API documentation.

## Step 4: Set Up Frontend

### In a new terminal window
```bash
cd /Users/jaz/farlab_rag_app/frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

You should see:
```
VITE ready in XXX ms
Local: http://localhost:5173
```

## Step 5: Access the Application

1. **Frontend**: Open http://localhost:5173 in your browser
2. **Backend API**: http://localhost:8000
3. **API Documentation**: http://localhost:8000/docs

## Step 6: Test the Application

### Upload a document
1. In the browser, click "Choose File"
2. Select a `.txt`, `.pdf`, or `.docx` file
3. Click "Upload"
4. Wait for processing (you'll see progress in backend logs)

### Ask a question
1. Type a question about your document in the chat input
2. Press Send
3. Watch the AI response stream in real-time

## Troubleshooting

### PostgreSQL Issues

**Database won't start:**
```bash
# Check if port 5432 is already in use
lsof -i :5432

# Stop existing PostgreSQL if needed
brew services stop postgresql

# Restart the container
docker-compose restart postgres
```

**Connection errors:**
```bash
# Verify DATABASE_URL in backend/.env matches docker-compose.yml
# Default: postgresql://raguser:ragpassword@localhost:5432/ragdb

# Test connection
docker exec -it farlab_rag_postgres psql -U raguser -d ragdb
```

### Ollama Issues

**Ollama not responding:**
```bash
# Check if Ollama is running
ollama list

# Restart Ollama
pkill ollama
ollama serve
```

**Model not found:**
```bash
# List available models
ollama list

# Pull the model you need
ollama pull llama2
```

### Backend Issues

**Import errors:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

**Port 8000 already in use:**
```bash
# Find and kill process using port 8000
lsof -i :8000
kill -9 <PID>

# Or use a different port
uvicorn app.main:app --reload --port 8001
```

### Frontend Issues

**Port 5173 already in use:**
```bash
# Kill process on port 5173
lsof -i :5173
kill -9 <PID>

# Or edit vite.config.ts to use different port
```

**API connection errors:**
```bash
# Check frontend/.env
# Should contain: VITE_API_BASE_URL=http://localhost:8000

# Check CORS settings in backend/app/main.py
# Should include: allow_origins=["http://localhost:5173"]
```

### Embedding Model Issues

**Model downloading slow:**
```bash
# Models are auto-downloaded on first use
# Manual download (optional):
cd backend
source venv/bin/activate
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"
```

## Development Workflow

### Starting everything
```bash
# Terminal 1: Database
docker-compose up -d

# Terminal 2: Ollama
ollama serve

# Terminal 3: Backend
cd backend
source venv/bin/activate
uvicorn app.main:app --reload

# Terminal 4: Frontend
cd frontend
npm run dev
```

### Stopping everything
```bash
# Stop backend: Ctrl+C in Terminal 3
# Stop frontend: Ctrl+C in Terminal 4
# Stop Ollama: Ctrl+C in Terminal 2
# Stop database: docker-compose down
```

## Next Steps

1. **Upload test documents** from `source_documents/`
2. **Ask questions** about your documents
3. **Monitor logs** in backend terminal for debugging
4. **Explore API docs** at http://localhost:8000/docs

## Configuration Tips

### Adjust chunk size
Edit `backend/.env`:
```bash
CHUNK_SIZE=1024      # Larger chunks for more context
CHUNK_OVERLAP=100    # More overlap for better coherence
```

### Change LLM model
```bash
# Pull a different model
ollama pull mistral

# Update backend/.env
OLLAMA_MODEL=mistral
```

### Adjust similarity threshold
Edit `backend/.env`:
```bash
SIMILARITY_THRESHOLD=0.6  # Lower = more results (less strict)
TOP_K_RESULTS=10          # More chunks for context
```

## Useful Commands

```bash
# View database tables
docker exec -it farlab_rag_postgres psql -U raguser -d ragdb -c "\\dt"

# Count documents
docker exec -it farlab_rag_postgres psql -U raguser -d ragdb -c "SELECT COUNT(*) FROM documents;"

# Reset database (delete all data)
docker-compose down -v
docker-compose up -d

# View backend logs
cd backend
source venv/bin/activate
uvicorn app.main:app --log-level debug

# Run with auto-reload
uvicorn app.main:app --reload --log-level info
```

## Success Indicators

✅ PostgreSQL running: `docker-compose ps` shows "Up"
✅ Ollama running: `ollama list` shows your model
✅ Backend running: http://localhost:8000 shows `{"message": "FARLAB RAG API is running"}`
✅ Frontend running: http://localhost:5173 loads the UI
✅ Document upload works: File processes without errors
✅ Query works: Questions return AI responses with sources

Enjoy using your personal RAG chatbot! 🚀
