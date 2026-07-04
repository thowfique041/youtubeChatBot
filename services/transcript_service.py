from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from utils.text_cleaner import clean_transcript
from utils.logger import setup_logger
import config

logger = setup_logger(__name__)

class TranscriptService:
    """
    Service to clean and chunk transcripts.
    """
    
    @staticmethod
    def process_transcript(raw_text: str) -> List[Document]:
        """
        Cleans the transcript and splits it into chunks.
        
        Args:
            raw_text: The raw transcript text.
            
        Returns:
            A list of Document chunks.
        """
        logger.info("Cleaning transcript...")
        cleaned_text = clean_transcript(raw_text)
        
        logger.info(f"Splitting transcript with chunk_size={config.CHUNK_SIZE}, chunk_overlap={config.CHUNK_OVERLAP}...")
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.CHUNK_SIZE,
            chunk_overlap=config.CHUNK_OVERLAP
        )
        
        # Create langchain Document objects
        documents = splitter.create_documents([cleaned_text])
        logger.info(f"Created {len(documents)} document chunks.")
        
        return documents
