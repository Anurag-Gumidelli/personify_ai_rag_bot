from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # LLM Configuration
    openai_api_key: str
    llm_model: str = "gpt-5-nano-2025-08-07"
    llm_temperature: float = 0.7
    llm_max_tokens: int = 200  # Limit to ~150 words max
    
    # Application
    environment: str = "development"
    api_url: str = "http://localhost:8000"
    frontend_url: str = "http://localhost:5173"
    
    # ChromaDB
    chroma_persist_dir: str = "./chroma_db"
    chroma_collection_name: str = "personify_knowledge_base"
    
    # RAG Configuration
    chunk_size: int = 1000
    chunk_overlap: int = 200
    retrieval_top_k: int = 5
    
    # Knowledge Base
    knowledge_base_path: str = "./knowledge_base"
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
