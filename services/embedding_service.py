from langchain_google_genai import GoogleGenerativeAIEmbeddings
from utils.logger import setup_logger
import config

logger = setup_logger(__name__)

class EmbeddingService:
    """
    Service to handle vector embeddings generation using Google Generative AI.
    """
    
    @staticmethod
    def get_embeddings() -> GoogleGenerativeAIEmbeddings:
        """
        Initializes and returns the Google Generative AI Embeddings instance.
        
        Returns:
            GoogleGenerativeAIEmbeddings instance.
        """
        logger.info(f"Initializing Google Generative AI Embeddings with model: {config.EMBEDDING_MODEL}")
        return GoogleGenerativeAIEmbeddings(
            model=config.EMBEDDING_MODEL
        )
