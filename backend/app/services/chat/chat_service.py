"""
Chat service that orchestrates the RAG pipeline.
"""
from typing import List, Dict, Optional
import logging
from app.services.rag.document_loader import DocumentLoader
from app.services.rag.text_chunker import TextChunker
from app.services.rag.vector_store import VectorStore
from app.services.llm.openai_service import OpenAIService
from app.services.llm.prompt_builder import PromptBuilder

logger = logging.getLogger(__name__)


class ChatService:
    """Main service for handling chat interactions with RAG pipeline."""
    
    def __init__(
        self,
        openai_api_key: str,
        knowledge_base_path: str,
        chroma_persist_dir: str,
        chroma_collection_name: str,
        llm_model: str = "gpt-5-nano-2025-08-07",
        llm_temperature: float = 0.7,
        llm_max_tokens: int = 200,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
        retrieval_top_k: int = 5
    ):
        """
        Initialize chat service.
        
        Args:
            openai_api_key: OpenAI API key
            knowledge_base_path: Path to knowledge base directory
            chroma_persist_dir: ChromaDB persistence directory
            chroma_collection_name: ChromaDB collection name
            llm_model: LLM model to use
            llm_temperature: LLM temperature
            llm_max_tokens: Maximum tokens for LLM
            chunk_size: Text chunk size
            chunk_overlap: Text chunk overlap
            retrieval_top_k: Number of chunks to retrieve
        """
        self.knowledge_base_path = knowledge_base_path
        self.retrieval_top_k = retrieval_top_k
        
        # Initialize components
        self.document_loader = DocumentLoader(knowledge_base_path)
        self.text_chunker = TextChunker(chunk_size, chunk_overlap)
        self.vector_store = VectorStore(
            chroma_persist_dir,
            chroma_collection_name,
            openai_api_key
        )
        self.llm_service = OpenAIService(
            openai_api_key,
            llm_model,
            llm_temperature,
            llm_max_tokens
        )
        self.prompt_builder = PromptBuilder(knowledge_base_path)
        
        self._is_initialized = False
        
        logger.info("Chat service initialized")
    
    def initialize_knowledge_base(self, force_reload: bool = False) -> Dict:
        """
        Load and index the knowledge base.
        
        Args:
            force_reload: If True, reload even if already initialized
            
        Returns:
            Status dictionary with information about the initialization
        """
        try:
            # Check if already initialized
            if self._is_initialized and not force_reload:
                count = self.vector_store.get_collection_count()
                return {
                    "status": "already_initialized",
                    "message": "Knowledge base already loaded",
                    "chunk_count": count
                }
            
            logger.info("Initializing knowledge base...")
            
            # Reset collection if force reload
            if force_reload:
                logger.info("Force reload: resetting collection")
                self.vector_store.reset_collection()
            
            # Load documents
            documents = self.document_loader.load_documents()
            
            if not documents:
                return {
                    "status": "error",
                    "message": "No documents found in knowledge base"
                }
            
            # Chunk documents
            chunks = self.text_chunker.chunk_documents(documents)
            
            if not chunks:
                return {
                    "status": "error",
                    "message": "No chunks created from documents"
                }
            
            # Add to vector store
            self.vector_store.add_chunks(chunks)
            
            self._is_initialized = True
            
            return {
                "status": "success",
                "message": "Knowledge base initialized successfully",
                "document_count": len(documents),
                "chunk_count": len(chunks)
            }
            
        except Exception as e:
            logger.error(f"Error initializing knowledge base: {e}")
            return {
                "status": "error",
                "message": f"Error initializing knowledge base: {str(e)}"
            }
    
    def chat(
        self,
        message: str,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> str:
        """
        Process a chat message and generate a response.
        
        Args:
            message: User's message
            conversation_history: Previous messages in conversation
            
        Returns:
            Generated response
        """
        try:
            # Check if initialized
            if not self._is_initialized:
                logger.warning("Knowledge base not initialized, initializing now...")
                init_result = self.initialize_knowledge_base()
                if init_result["status"] == "error":
                    return "I'm having trouble accessing my knowledge base. Please try again later."
            
            # Retrieve relevant context
            search_results = self.vector_store.search(
                query=message,
                top_k=self.retrieval_top_k
            )
            
            # Format context
            context = self.prompt_builder.format_context(search_results)
            
            # Build system prompt
            system_prompt = self.prompt_builder.build_system_prompt()
            
            # Generate response
            if context:
                response = self.llm_service.generate_response(
                    system_prompt=system_prompt,
                    user_message=message,
                    context=context,
                    conversation_history=conversation_history
                )
            else:
                # No relevant context found
                logger.warning(f"No relevant context found for: {message}")
                response = self.prompt_builder.build_fallback_response()
            
            return response
            
        except Exception as e:
            logger.error(f"Error processing chat message: {e}")
            return "I apologize, but I encountered an error processing your message. Please try again."
    
    def get_status(self) -> Dict:
        """
        Get the status of the chat service.
        
        Returns:
            Status dictionary
        """
        try:
            chunk_count = self.vector_store.get_collection_count()
            return {
                "initialized": self._is_initialized,
                "chunk_count": chunk_count,
                "status": "ready" if self._is_initialized else "not_initialized"
            }
        except Exception as e:
            logger.error(f"Error getting status: {e}")
            return {
                "initialized": False,
                "status": "error",
                "error": str(e)
            }
