"""
OpenAI LLM service for generating responses.
"""
from openai import OpenAI
from typing import List, Dict, Optional
import logging

logger = logging.getLogger(__name__)


class OpenAIService:
    """Service for interacting with OpenAI's API."""
    
    def __init__(
        self,
        api_key: str,
        model: str = "gpt-5-nano-2025-08-07",
        temperature: float = 0.7,
        max_tokens: int = 200
    ):
        """
        Initialize OpenAI service.
        
        Args:
            api_key: OpenAI API key
            model: Model to use
            temperature: Sampling temperature
            max_tokens: Maximum tokens in response
        """
        self.client = OpenAI(api_key=api_key)
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        
        logger.info(f"Initialized OpenAI service with model: {model}")
    
    def generate_response(
        self,
        system_prompt: str,
        user_message: str,
        context: Optional[str] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> str:
        """
        Generate a response using OpenAI.
        
        Args:
            system_prompt: System prompt defining personality and behavior
            user_message: User's message
            context: Retrieved context from knowledge base
            conversation_history: Previous messages in conversation
            
        Returns:
            Generated response text
        """
        try:
            # Build messages
            messages = [
                {"role": "system", "content": system_prompt}
            ]
            
            # Add conversation history if provided
            if conversation_history:
                messages.extend(conversation_history)
            
            # Add context if provided
            if context:
                context_message = f"Here is relevant information from the knowledge base:\n\n{context}\n\nPlease use this information to answer the user's question."
                messages.append({"role": "system", "content": context_message})
            
            # Add user message
            messages.append({"role": "user", "content": user_message})
            
            # Generate response
            logger.info(f"Generating response for: {user_message[:50]}...")
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )
            
            generated_text = response.choices[0].message.content
            
            logger.info(f"Generated response ({len(generated_text)} characters)")
            return generated_text
            
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            raise
    
    def generate_streaming_response(
        self,
        system_prompt: str,
        user_message: str,
        context: Optional[str] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ):
        """
        Generate a streaming response using OpenAI.
        
        Args:
            system_prompt: System prompt defining personality and behavior
            user_message: User's message
            context: Retrieved context from knowledge base
            conversation_history: Previous messages in conversation
            
        Yields:
            Response chunks as they are generated
        """
        try:
            # Build messages (same as non-streaming)
            messages = [
                {"role": "system", "content": system_prompt}
            ]
            
            if conversation_history:
                messages.extend(conversation_history)
            
            if context:
                context_message = f"Here is relevant information from the knowledge base:\n\n{context}\n\nPlease use this information to answer the user's question."
                messages.append({"role": "system", "content": context_message})
            
            messages.append({"role": "user", "content": user_message})
            
            # Generate streaming response
            logger.info(f"Generating streaming response for: {user_message[:50]}...")
            
            stream = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                stream=True
            )
            
            for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    yield chunk.choices[0].delta.content
                    
        except Exception as e:
            logger.error(f"Error generating streaming response: {e}")
            raise
