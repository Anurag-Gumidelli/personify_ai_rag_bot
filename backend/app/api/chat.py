"""
Chat API endpoints.
"""
from fastapi import APIRouter, HTTPException, Depends
from app.models.chat import (
    ChatRequest,
    ChatResponse,
    InitializeRequest,
    InitializeResponse,
    StatusResponse
)
from app.services.chat.chat_service import ChatService
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api", tags=["chat"])

# Global chat service instance
_chat_service: ChatService = None


def get_chat_service() -> ChatService:
    """Dependency to get or create chat service instance."""
    global _chat_service
    
    if _chat_service is None:
        logger.info("Creating chat service instance")
        _chat_service = ChatService(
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
    
    return _chat_service


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    chat_service: ChatService = Depends(get_chat_service)
) -> ChatResponse:
    """
    Send a message and get a response.
    
    Args:
        request: Chat request with message and optional conversation history
        
    Returns:
        Chat response with generated answer
    """
    try:
        logger.info(f"Received chat request: {request.message[:50]}...")
        
        # Convert conversation history to dict format if provided
        conversation_history = None
        if request.conversation_history:
            conversation_history = [
                {"role": msg.role, "content": msg.content}
                for msg in request.conversation_history
            ]
        
        # Generate response
        response = chat_service.chat(
            message=request.message,
            conversation_history=conversation_history
        )
        
        return ChatResponse(response=response, status="success")
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/initialize", response_model=InitializeResponse)
async def initialize_knowledge_base(
    request: InitializeRequest,
    chat_service: ChatService = Depends(get_chat_service)
) -> InitializeResponse:
    """
    Initialize or reload the knowledge base.
    
    Args:
        request: Initialize request with optional force_reload flag
        
    Returns:
        Initialization status and statistics
    """
    try:
        logger.info(f"Initializing knowledge base (force_reload={request.force_reload})")
        
        result = chat_service.initialize_knowledge_base(
            force_reload=request.force_reload
        )
        
        return InitializeResponse(**result)
        
    except Exception as e:
        logger.error(f"Error in initialize endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/status", response_model=StatusResponse)
async def get_status(
    chat_service: ChatService = Depends(get_chat_service)
) -> StatusResponse:
    """
    Get the status of the chat service.
    
    Returns:
        Status information including initialization state and chunk count
    """
    try:
        status = chat_service.get_status()
        return StatusResponse(**status)
        
    except Exception as e:
        logger.error(f"Error in status endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))
