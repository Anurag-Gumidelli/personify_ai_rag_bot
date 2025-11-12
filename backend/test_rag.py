"""
Test script for RAG pipeline.
Run this to verify the RAG pipeline is working correctly.
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.chat.chat_service import ChatService
from app.core.config import settings
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def main():
    """Test the RAG pipeline."""
    print("=" * 60)
    print("Testing Personify AI RAG Pipeline")
    print("=" * 60)
    print()
    
    try:
        # Initialize chat service
        print("1. Initializing chat service...")
        chat_service = ChatService(
            openai_api_key=settings.openai_api_key,
            knowledge_base_path=settings.knowledge_base_path,
            chroma_persist_dir=settings.chroma_persist_dir,
            chroma_collection_name=settings.chroma_collection_name,
            llm_model=settings.llm_model,
            llm_temperature=settings.llm_temperature,
            llm_max_tokens=settings.llm_max_tokens,
            chunk_size=settings.chunk_size,
            chunk_overlap=settings.chunk_overlap,
            retrieval_top_k=settings.retrieval_top_k
        )
        print("✓ Chat service initialized")
        print()
        
        # Initialize knowledge base
        print("2. Loading knowledge base...")
        result = chat_service.initialize_knowledge_base(force_reload=True)
        print(f"✓ Status: {result['status']}")
        print(f"✓ Message: {result['message']}")
        if 'document_count' in result:
            print(f"✓ Documents loaded: {result['document_count']}")
        if 'chunk_count' in result:
            print(f"✓ Chunks created: {result['chunk_count']}")
        print()
        
        # Test queries
        test_queries = [
            "What are your Python skills?",
            "Tell me about your work at Ciena",
            "What projects have you built?",
            "Where did you go to school?"
        ]
        
        print("3. Testing chat queries...")
        print()
        
        for i, query in enumerate(test_queries, 1):
            print(f"Query {i}: {query}")
            print("-" * 60)
            
            response = chat_service.chat(query)
            print(f"Response: {response}")
            print()
            print("=" * 60)
            print()
        
        # Check status
        print("4. Checking service status...")
        status = chat_service.get_status()
        print(f"✓ Initialized: {status['initialized']}")
        print(f"✓ Chunk count: {status['chunk_count']}")
        print(f"✓ Status: {status['status']}")
        print()
        
        print("=" * 60)
        print("✓ All tests passed!")
        print("=" * 60)
        
    except Exception as e:
        print(f"✗ Error: {e}")
        logger.exception("Test failed")
        sys.exit(1)


if __name__ == "__main__":
    main()
