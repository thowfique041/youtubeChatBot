from typing import List, Optional
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from utils.logger import setup_logger
from utils.helpers import extract_youtube_id
import config

logger = setup_logger(__name__)

class VectorStoreService:
    """
    Service to manage FAISS vector database operations.
    """
    
    @staticmethod
    def create_vector_store(
        documents: List[Document], 
        embeddings: Embeddings, 
        video_id: str
    ) -> Optional[FAISS]:
        """
        Creates a FAISS vector store from documents and embeddings, and saves it locally.
        
        Args:
            documents: List of Document chunks.
            embeddings: Embeddings model instance.
            video_id: The YouTube video ID.
            
        Returns:
            FAISS vector store instance if successful, None otherwise.
        """
        logger.info(f"Creating FAISS vector store for video: {video_id}")
        try:
            vector_store = FAISS.from_documents(documents, embeddings)
            
            # Save vector store locally
            save_path = config.VECTORDB_DIR / video_id
            vector_store.save_local(str(save_path))
            logger.info(f"Saved FAISS vector store locally to {save_path}")
            
            return vector_store
        except Exception as e:
            logger.error(f"Failed to create/save FAISS vector store: {e}")
            return None
            
    @staticmethod
    def load_vector_store(
        embeddings: Embeddings, 
        video_id: str
    ) -> Optional[FAISS]:
        """
        Loads a FAISS vector store from local storage.
        
        Args:
            embeddings: Embeddings model instance.
            video_id: The YouTube video ID.
            
        Returns:
            FAISS vector store instance if exists, None otherwise.
        """
        save_path = config.VECTORDB_DIR / video_id
        if not save_path.exists():
            logger.info(f"No local FAISS vector store found at {save_path}")
            return None
            
        logger.info(f"Loading FAISS vector store from {save_path}")
        try:
            # Allow dangerous deserialization since we create and save it locally ourselves
            vector_store = FAISS.load_local(
                str(save_path), 
                embeddings, 
                allow_dangerous_deserialization=True
            )
            return vector_store
        except Exception as e:
            logger.error(f"Failed to load FAISS vector store: {e}")
            return None
