"""
Pydantic models for chat API requests and responses.
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict


class ChatMessage(BaseModel):
    """Represents a single chat message."""
    role: str = Field(..., description="Role of the message sender (user or assistant)")
    content: str = Field(..., description="Content of the message")


class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    message: str = Field(..., description="User's message", min_length=1)
    conversation_history: Optional[List[ChatMessage]] = Field(
        default=None,
        description="Previous messages in the conversation"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "What are your Python skills?",
                "conversation_history": [
                    {"role": "user", "content": "Hello!"},
                    {"role": "assistant", "content": "Hi! How can I help you today?"}
                ]
            }
        }


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    response: str = Field(..., description="Generated response")
    status: str = Field(default="success", description="Status of the request")
    
    class Config:
        json_schema_extra = {
            "example": {
                "response": "I have extensive experience with Python...",
                "status": "success"
            }
        }


class InitializeRequest(BaseModel):
    """Request model for knowledge base initialization."""
    force_reload: bool = Field(
        default=False,
        description="Force reload even if already initialized"
    )


class InitializeResponse(BaseModel):
    """Response model for knowledge base initialization."""
    status: str = Field(..., description="Status of initialization")
    message: str = Field(..., description="Status message")
    document_count: Optional[int] = Field(None, description="Number of documents loaded")
    chunk_count: Optional[int] = Field(None, description="Number of chunks created")
    
    class Config:
        json_schema_extra = {
            "example": {
                "status": "success",
                "message": "Knowledge base initialized successfully",
                "document_count": 8,
                "chunk_count": 156
            }
        }


class StatusResponse(BaseModel):
    """Response model for status endpoint."""
    initialized: bool = Field(..., description="Whether knowledge base is initialized")
    chunk_count: int = Field(..., description="Number of chunks in vector store")
    status: str = Field(..., description="Overall status")
    error: Optional[str] = Field(None, description="Error message if any")
    
    class Config:
        json_schema_extra = {
            "example": {
                "initialized": True,
                "chunk_count": 156,
                "status": "ready"
            }
        }
