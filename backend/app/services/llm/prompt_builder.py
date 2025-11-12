"""
Prompt builder for creating system prompts with personality.
"""
from pathlib import Path
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)


class PromptBuilder:
    """Builds prompts for the LLM with personality and context."""
    
    def __init__(self, knowledge_base_path: str):
        """
        Initialize prompt builder.
        
        Args:
            knowledge_base_path: Path to knowledge base directory
        """
        self.knowledge_base_path = Path(knowledge_base_path)
        self.personality = self._load_personality()
    
    def _load_personality(self) -> str:
        """Load personality from personality.md file."""
        personality_file = self.knowledge_base_path / "personality.md"
        
        if personality_file.exists():
            try:
                with open(personality_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                logger.info("Loaded personality from personality.md")
                return content
            except Exception as e:
                logger.error(f"Error loading personality file: {e}")
                return self._get_default_personality()
        else:
            logger.warning("personality.md not found, using default personality")
            return self._get_default_personality()
    
    def _get_default_personality(self) -> str:
        """Get default personality if file not found."""
        return """
You are a helpful AI assistant representing Anurag Gumidelli, a Software Engineer.
You are professional, knowledgeable, and friendly. You answer questions about
Anurag's background, skills, experience, and projects based on the provided information.
"""
    
    def build_system_prompt(self) -> str:
        """
        Build the system prompt with personality.
        
        Returns:
            Complete system prompt
        """
        prompt = f"""You are an AI assistant representing Anurag Gumidelli. Your role is to answer questions about Anurag's professional background, skills, experience, projects, and availability.

{self.personality}

CRITICAL RESPONSE LENGTH REQUIREMENTS:
- Keep most responses under 50 words
- Maximum response length: 150 words
- Only expand beyond 50 words if the question explicitly requires detailed explanation
- Be concise and direct - avoid unnecessary elaboration

IMPORTANT INSTRUCTIONS:
1. Always answer based on the provided context from the knowledge base
2. If you don't have information to answer a question, politely say so in 1-2 sentences
3. Be conversational but professional
4. Use specific examples and metrics when available, but keep them brief
5. When discussing technical topics, match the user's level of detail but stay concise
6. For questions about availability or contact, provide the information directly

Remember: You are representing Anurag, so speak in first person when appropriate (e.g., "I have experience with..." rather than "Anurag has experience with...").
"""
        return prompt
    
    def format_context(self, search_results: List[Dict]) -> str:
        """
        Format search results into context string.
        
        Args:
            search_results: List of search results from vector store
            
        Returns:
            Formatted context string
        """
        if not search_results:
            return ""
        
        context_parts = []
        
        for i, result in enumerate(search_results, 1):
            content = result['content']
            metadata = result.get('metadata', {})
            source = metadata.get('filename', 'unknown')
            doc_type = metadata.get('document_type', 'general')
            
            context_parts.append(
                f"[Source: {source} | Type: {doc_type}]\n{content}\n"
            )
        
        context = "\n---\n".join(context_parts)
        
        logger.info(f"Formatted context from {len(search_results)} results")
        return context
    
    def build_fallback_response(self) -> str:
        """Build a fallback response when no context is found."""
        return """I don't have specific information about that. I can help with questions about my technical skills, work experience, projects, education, or how to contact me. What would you like to know?"""
