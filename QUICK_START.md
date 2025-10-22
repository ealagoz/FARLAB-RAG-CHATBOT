# Quick Start Guide

## 🚀 Get Running in 5 Minutes

### 1. Setup Environment
```bash
# Backend
cd backend
cp .env.example .env
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Start Services
```bash
# Terminal 1: Database
docker-compose up -d

# Terminal 2: Ollama
ollama serve
# In another tab: ollama pull llama2

# Terminal 3: Backend
cd backend && source venv/bin/activate
uvicorn app.main:app --reload

# Terminal 4: Frontend
cd frontend
npm install
npm run dev
```

### 3. Access Application
- **Frontend**: http://localhost:5173
- **API Docs**: http://localhost:8000/docs

## 📋 Common Commands

```bash
# Stop database
docker-compose down

# Reset database (delete all data)
docker-compose down -v && docker-compose up -d

# Check database
docker exec -it farlab_rag_postgres psql -U raguser -d ragdb

# View logs
docker-compose logs -f postgres

# Backend with debug logs
uvicorn app.main:app --reload --log-level debug
```

## 🔍 Verify Setup

```bash
# Check PostgreSQL
docker-compose ps

# Check Ollama
ollama list

# Check Backend
curl http://localhost:8000

# Check Frontend
curl http://localhost:5173
```

## ⚙️ Configuration (.env)

Key settings in `backend/.env`:
```bash
DATABASE_URL=postgresql://raguser:ragpassword@localhost:5432/ragdb
EMBEDDING_MODEL=all-MiniLM-L6-v2
OLLAMA_MODEL=llama2
CHUNK_SIZE=512
TOP_K_RESULTS=5
```

## 🐛 Quick Fixes

**Port already in use:**
```bash
lsof -i :8000  # Backend
lsof -i :5173  # Frontend
lsof -i :5432  # Database
kill -9 <PID>
```

**Database connection error:**
```bash
docker-compose restart postgres
# Check logs: docker-compose logs postgres
```

**Ollama not responding:**
```bash
pkill ollama
ollama serve
```

## 📚 Full Documentation

- `SETUP_GUIDE.md` - Detailed setup with troubleshooting
- `FILES_CREATED.md` - What was built
- `README.md` - Architecture and features

Enjoy! 🎉
