# Testing Guide - RAG Pipeline

## Quick Start

### 1. Start the FastAPI Server

```bash
cd backend
source ../venv/bin/activate
uvicorn app.main:app --reload
```

The server will start at http://localhost:8000

### 2. View API Documentation

Visit http://localhost:8000/docs for interactive API documentation (Swagger UI)

### 3. Test with the Test Script

In a new terminal:

```bash
cd backend
source ../venv/bin/activate
python test_rag.py
```

This will:
- Initialize the chat service
- Load and index your knowledge base
- Run test queries
- Display responses

### 4. Test with cURL

#### Initialize Knowledge Base
```bash
curl -X POST http://localhost:8000/api/initialize \
  -H "Content-Type: application/json" \
  -d '{"force_reload": false}'
```

#### Check Status
```bash
curl http://localhost:8000/api/status
```

#### Send a Chat Message
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What are your Python skills?"
  }'
```

#### Chat with Conversation History
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Tell me more about that",
    "conversation_history": [
      {"role": "user", "content": "What are your Python skills?"},
      {"role": "assistant", "content": "I have extensive Python experience..."}
    ]
  }'
```

## API Endpoints

### POST /api/initialize
Initialize or reload the knowledge base.

**Request:**
```json
{
  "force_reload": false
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Knowledge base initialized successfully",
  "document_count": 8,
  "chunk_count": 156
}
```

### GET /api/status
Get the status of the chat service.

**Response:**
```json
{
  "initialized": true,
  "chunk_count": 156,
  "status": "ready"
}
```

### POST /api/chat
Send a message and get a response.

**Request:**
```json
{
  "message": "What are your Python skills?",
  "conversation_history": [
    {"role": "user", "content": "Hello!"},
    {"role": "assistant", "content": "Hi! How can I help you?"}
  ]
}
```

**Response:**
```json
{
  "response": "I have extensive experience with Python...",
  "status": "success"
}
```

## Testing Checklist

- [ ] Server starts without errors
- [ ] Can access http://localhost:8000/docs
- [ ] `/api/initialize` successfully loads knowledge base
- [ ] `/api/status` shows initialized state
- [ ] `/api/chat` returns relevant responses
- [ ] Responses are accurate based on knowledge base
- [ ] Personality matches expectations
- [ ] Error handling works (try invalid requests)

## Common Issues

### Issue: "openai_api_key field required"
**Solution:** Make sure your `.env` file has `OPENAI_API_KEY` set

### Issue: "No documents found in knowledge base"
**Solution:** Verify `knowledge_base/` directory has `.md` files

### Issue: ChromaDB errors
**Solution:** Delete `chroma_db/` directory and reinitialize

### Issue: Import errors
**Solution:** Make sure you're in the `backend/` directory and virtual environment is activated

## Performance Expectations

- **Initialization:** 30-60 seconds (depends on knowledge base size)
- **First query:** 3-5 seconds (includes retrieval + LLM)
- **Subsequent queries:** 2-4 seconds
- **Chunk count:** ~150-200 for the current knowledge base

## Next Steps

Once testing is successful:
1. Build the frontend React application
2. Deploy backend to Railway/Render
3. Deploy frontend to Vercel
4. Add analytics and monitoring
