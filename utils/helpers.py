import re
from typing import Optional

def extract_youtube_id(url: str) -> Optional[str]:
    """
    Extracts the YouTube video ID from a given URL.
    
    Args:
        url: The YouTube video URL.
        
    Returns:
        The video ID if found, else None.
    """
    if not url:
        return None
        
    # Regular expression to match standard and shortened YouTube URLs
    regex = (
        r'(https?://)?(www\.)?'
        r'(youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/|youtube\.com/v/)'
        r'([^#\&\?]+)'
    )
    
    match = re.match(regex, url)
    if match:
        return match.group(4)
        
    return None

def is_valid_youtube_url(url: str) -> bool:
    """
    Validates if the given URL is a valid YouTube URL.
    
    Args:
        url: The URL to validate.
        
    Returns:
        True if valid, False otherwise.
    """
    return extract_youtube_id(url) is not None
