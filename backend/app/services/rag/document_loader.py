"""
Document loader for reading markdown files from the knowledge base.
"""
import os
from pathlib import Path
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)


class Document:
    """Represents a loaded document with content and metadata."""
    
    def __init__(self, content: str, metadata: Dict[str, str]):
        self.content = content
        self.metadata = metadata
    
    def __repr__(self):
        return f"Document(metadata={self.metadata}, content_length={len(self.content)})"


class DocumentLoader:
    """Loads markdown documents from the knowledge base directory."""
    
    def __init__(self, knowledge_base_path: str):
        self.knowledge_base_path = Path(knowledge_base_path)
        
        if not self.knowledge_base_path.exists():
            raise ValueError(f"Knowledge base path does not exist: {knowledge_base_path}")
    
    def load_documents(self) -> List[Document]:
        """
        Load all markdown files from the knowledge base directory.
        
        Returns:
            List of Document objects with content and metadata
        """
        documents = []
        
        # Find all .md files
        md_files = list(self.knowledge_base_path.glob("*.md"))
        
        if not md_files:
            logger.warning(f"No markdown files found in {self.knowledge_base_path}")
            return documents
        
        logger.info(f"Found {len(md_files)} markdown files")
        
        for file_path in md_files:
            try:
                # Read file content
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Create metadata
                metadata = {
                    "source": str(file_path),
                    "filename": file_path.name,
                    "document_type": self._infer_document_type(file_path.name)
                }
                
                # Create document
                doc = Document(content=content, metadata=metadata)
                documents.append(doc)
                
                logger.info(f"Loaded {file_path.name} ({len(content)} characters)")
                
            except Exception as e:
                logger.error(f"Error loading {file_path}: {e}")
                continue
        
        return documents
    
    def _infer_document_type(self, filename: str) -> str:
        """
        Infer the document type from the filename.
        
        Args:
            filename: Name of the file
            
        Returns:
            Document type string
        """
        filename_lower = filename.lower()
        
        if "profile" in filename_lower:
            return "profile"
        elif "skill" in filename_lower:
            return "skills"
        elif "experience" in filename_lower:
            return "experience"
        elif "project" in filename_lower:
            return "projects"
        elif "education" in filename_lower:
            return "education"
        elif "faq" in filename_lower:
            return "faq"
        elif "personality" in filename_lower:
            return "personality"
        elif "resume" in filename_lower:
            return "resume"
        else:
            return "general"
