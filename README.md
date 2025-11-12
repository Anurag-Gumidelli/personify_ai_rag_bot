# Personify AI RAG Bot

> An intelligent chatbot that represents you professionally, powered by RAG (Retrieval Augmented Generation) technology.

## 🎯 Project Vision

Create a conversational AI that acts as your digital representative, answering questions about your background, skills, and experience with a semi-professional coder personality. The bot uses RAG to retrieve accurate information from your personal knowledge base and responds in your unique voice.

## 📋 Documentation

- **[PROJECT_ROADMAP.md](./PROJECT_ROADMAP.md)** - Complete 7-phase development roadmap with timeline
- **[REQUIREMENTS.md](./REQUIREMENTS.md)** - Technical requirements, proposed tech stack, and system architecture
- **[KNOWLEDGE_BASE_TEMPLATE.md](./KNOWLEDGE_BASE_TEMPLATE.md)** - Template for creating your personal knowledge base

## 🚀 Quick Start

### 1. Review the Roadmap
Start by reading `PROJECT_ROADMAP.md` to understand the project phases and timeline.

### 2. Create Your Knowledge Base
Use `KNOWLEDGE_BASE_TEMPLATE.md` as a guide to create documents about yourself:
- `profile.md` - Basic information and contact
- `skills.md` - Technical skills and expertise
- `experience.md` - Work history and achievements
- `projects.md` - Portfolio of projects
- `education.md` - Education and certifications
- `personality.md` - Communication style guide
- `faq.md` - Common questions and answers

### 3. Set Up Development Environment
```bash
# Clone/navigate to project directory
cd personify_ai_rag_bot

# Create virtual environment (Python)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies (will be created in Phase 1)
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys
```

### 4. Follow the Roadmap
Implement each phase according to the roadmap, starting with Phase 1.

## 🛠️ Recommended Tech Stack

### Backend
- **Python 3.11+** with **FastAPI**
- **OpenAI GPT-4** or **Anthropic Claude** for LLM
- **Pinecone** or **ChromaDB** for vector database
- **Redis** for caching (optional)

### Frontend
- **React 18+** with **TypeScript**
- **TailwindCSS** for styling
- **shadcn/ui** for components
- **Vite** for build tooling

### Deployment
- **Vercel** for frontend
- **Railway** or **Render** for backend
- **GitHub Actions** for CI/CD

See `REQUIREMENTS.md` for detailed tech stack rationale and alternatives.

## 📊 Project Structure (Planned)

```
personify_ai_rag_bot/
├── backend/
│   ├── app/
│   │   ├── api/          # API endpoints
│   │   ├── core/         # Core functionality
│   │   ├── models/       # Data models
│   │   ├── services/     # Business logic
│   │   │   ├── rag/      # RAG pipeline
│   │   │   ├── llm/      # LLM integration
│   │   │   └── chat/     # Chat management
│   │   └── main.py       # FastAPI app
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── pages/        # Page components
│   │   ├── hooks/        # Custom hooks
│   │   ├── lib/          # Utilities
│   │   └── App.tsx
│   ├── public/
│   ├── package.json
│   └── vite.config.ts
├── knowledge_base/       # Your personal documents
│   ├── profile.md
│   ├── skills.md
│   ├── experience.md
│   ├── projects.md
│   └── ...
├── docs/                 # Additional documentation
├── scripts/              # Utility scripts
├── .github/
│   └── workflows/        # CI/CD
├── PROJECT_ROADMAP.md
├── REQUIREMENTS.md
├── KNOWLEDGE_BASE_TEMPLATE.md
└── README.md
```

## 🎯 Success Criteria

- ✅ Answers 90%+ of questions accurately
- ✅ Maintains consistent personality across conversations
- ✅ Responds in < 3 seconds on average
- ✅ Handles technical and casual questions appropriately
- ✅ Provides a delightful user experience

## 🔐 Security & Privacy

- No sensitive personal information in knowledge base
- API keys stored securely in environment variables
- Rate limiting to prevent abuse
- Input sanitization
- HTTPS only in production

## 📈 Future Enhancements

- Voice interaction capability
- Multi-language support
- Analytics dashboard
- A/B testing for personality variations
- Integration with calendar for scheduling
- Email integration for follow-ups

## 🤝 Contributing

This is a personal project, but feel free to fork and adapt for your own use!

## 📝 License

[Choose your license - MIT recommended for personal projects]

## 📧 Contact

For questions about this project, reach out via the chatbot once it's deployed! 😄

---

**Current Status**: Phase 2 Complete - Ready for Development  
**Next Step**: Run setup commands below to create project structure  
**Last Updated**: Nov 11, 2025

## 🚀 Quick Setup Commands

Run these commands to set up the project structure:

```bash
# Navigate to project directory
cd /Users/anuraggumidelli/Desktop/projects/personify_ai_rag_bot

# Create backend directory structure
mkdir -p backend/app/{api,core,models,services/{rag,llm,chat}}
mkdir -p backend/tests

# Create Python __init__.py files
touch backend/__init__.py
touch backend/app/__init__.py
touch backend/app/{api,core,models,services}/__init__.py
touch backend/app/services/{rag,llm,chat}/__init__.py
touch backend/tests/__init__.py

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# The requirements.txt and other config files are provided below
```
