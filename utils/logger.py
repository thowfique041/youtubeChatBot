import logging
import sys
from pathlib import Path
import config

def setup_logger(name: str) -> logging.Logger:
    """
    Sets up a logger with the specified name.
    
    Args:
        name: The name of the logger.
        
    Returns:
        A configured logging.Logger instance.
    """
    logger = logging.getLogger(name)
    
    # If logger is already configured, return it
    if logger.hasHandlers():
        return logger
        
    logger.setLevel(getattr(logging, config.LOG_LEVEL))
    
    # Create formatters
    formatter = logging.Formatter(config.LOG_FORMAT)
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler
    try:
        file_handler = logging.FileHandler(config.LOG_FILE, encoding="utf-8")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    except Exception as e:
        print(f"Failed to set up file logger: {e}", file=sys.stderr)
        
    return logger
