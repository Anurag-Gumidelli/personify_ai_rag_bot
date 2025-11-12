# Backend - Personify AI RAG Bot

## Setup

1. Create virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create .env file:
```bash
cp ../.env.example ../.env
# Edit .env with your OpenAI API key
```

4. Run the server:
```bash
cd backend
uvicorn app.main:app --reload
```

5. Visit http://localhost:8000/docs for API documentation

## Project Structure

```
backend/
├── app/
│   ├── api/          # API endpoints
│   ├── core/         # Core configuration
│   ├── models/       # Data models
│   └── services/     # Business logic
│       ├── rag/      # RAG pipeline
│       ├── llm/      # LLM integration
│       └── chat/     # Chat management
├── tests/            # Test files
└── requirements.txt  # Dependencies
```

## Development

### Running Tests
```bash
pytest
```

### Code Style
```bash
black app/
flake8 app/
```
