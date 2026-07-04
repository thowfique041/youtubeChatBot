import re

def clean_transcript(text: str) -> str:
    """
    Cleans the transcript text by removing extra whitespaces, newlines,
    and any non-standard characters if necessary.
    
    Args:
        text: The raw transcript text.
        
    Returns:
        The cleaned transcript text.
    """
    if not text:
        return ""
        
    # Replace multiple spaces/newlines with a single space
    cleaned = re.sub(r"\s+", " ", text)
    
    # Strip leading/trailing whitespaces
    cleaned = cleaned.strip()
    
    return cleaned
