from typing import List, Tuple
from utils.logger import setup_logger

logger = setup_logger(__name__)

class ChatService:
    """
    Service to manage chat history and session states.
    """
    
    def __init__(self):
        self.history: List[Tuple[str, str]] = []
        
    def add_message(self, user_msg: str, ai_msg: str) -> None:
        """
        Adds a message pair to the chat history.
        
        Args:
            user_msg: The user's message.
            ai_msg: The AI's response.
        """
        self.history.append((user_msg, ai_msg))
        logger.info(f"Added message to history. Current history length: {len(self.history)}")
        
    def get_history(self) -> List[Tuple[str, str]]:
        """
        Returns the full chat history.
        
        Returns:
            List of (user_msg, ai_msg) tuples.
        """
        return self.history
        
    def clear_history(self) -> None:
        """
        Clears the chat history.
        """
        self.history.clear()
        logger.info("Chat history cleared.")
