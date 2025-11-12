"""
Text chunking utilities for splitting documents into smaller pieces.
"""
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)


class TextChunk:
    """Represents a chunk of text with metadata."""
    
    def __init__(self, content: str, metadata: Dict[str, any]):
        self.content = content
        self.metadata = metadata
    
    def __repr__(self):
        return f"TextChunk(content_length={len(self.content)}, metadata={self.metadata})"


class TextChunker:
    """Splits documents into smaller chunks for embedding."""
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        """
        Initialize the text chunker.
        
        Args:
            chunk_size: Maximum size of each chunk in characters
            chunk_overlap: Number of characters to overlap between chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        
        if chunk_overlap >= chunk_size:
            raise ValueError("chunk_overlap must be less than chunk_size")
    
    def chunk_text(self, text: str, metadata: Dict[str, str]) -> List[TextChunk]:
        """
        Split text into overlapping chunks.
        
        Args:
            text: Text to chunk
            metadata: Metadata to attach to each chunk
            
        Returns:
            List of TextChunk objects
        """
        if not text or not text.strip():
            logger.warning("Empty text provided for chunking")
            return []
        
        chunks = []
        start = 0
        chunk_index = 0
        
        while start < len(text):
            # Calculate end position
            end = start + self.chunk_size
            
            # If this is not the last chunk, try to break at a sentence or paragraph
            if end < len(text):
                # Look for paragraph break first
                paragraph_break = text.rfind('\n\n', start, end)
                if paragraph_break != -1 and paragraph_break > start:
                    end = paragraph_break + 2  # Include the newlines
                else:
                    # Look for sentence break
                    sentence_break = max(
                        text.rfind('. ', start, end),
                        text.rfind('! ', start, end),
                        text.rfind('? ', start, end)
                    )
                    if sentence_break != -1 and sentence_break > start:
                        end = sentence_break + 2  # Include the punctuation and space
            
            # Extract chunk
            chunk_text = text[start:end].strip()
            
            if chunk_text:
                # Create chunk metadata
                chunk_metadata = {
                    **metadata,
                    "chunk_index": chunk_index,
                    "start_char": start,
                    "end_char": end
                }
                
                chunks.append(TextChunk(content=chunk_text, metadata=chunk_metadata))
                chunk_index += 1
            
            # Move start position (with overlap)
            start = end - self.chunk_overlap
            
            # Prevent infinite loop
            if start <= 0 or end >= len(text):
                break
        
        logger.info(f"Created {len(chunks)} chunks from text of length {len(text)}")
        return chunks
    
    def chunk_documents(self, documents: List) -> List[TextChunk]:
        """
        Chunk multiple documents.
        
        Args:
            documents: List of Document objects
            
        Returns:
            List of all TextChunk objects
        """
        all_chunks = []
        
        for doc in documents:
            chunks = self.chunk_text(doc.content, doc.metadata)
            all_chunks.extend(chunks)
        
        logger.info(f"Created {len(all_chunks)} total chunks from {len(documents)} documents")
        return all_chunks
