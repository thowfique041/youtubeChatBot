from langchain_google_genai import ChatGoogleGenerativeAI
from utils.logger import setup_logger
import config

logger = setup_logger(__name__)

class LLMService:
    """
    Service to handle LLM initialization and interactions using Google Generative AI.
    """
    
    @staticmethod
    def get_llm() -> ChatGoogleGenerativeAI:
        """
        Initializes and returns the ChatGoogleGenerativeAI instance.
        
        Returns:
            ChatGoogleGenerativeAI instance.
        """
        logger.info(f"Initializing ChatGoogleGenerativeAI with model: {config.LLM_MODEL}, temperature: {config.TEMPERATURE}")
        return ChatGoogleGenerativeAI(
            model=config.LLM_MODEL,
            temperature=config.TEMPERATURE
        )
