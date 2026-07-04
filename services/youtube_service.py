from typing import Optional
from youtube_transcript_api import YouTubeTranscriptApi
from utils.helpers import extract_youtube_id
from utils.logger import setup_logger
import config

logger = setup_logger(__name__)

class YouTubeService:
    """
    Service to handle YouTube video transcript extraction.
    """
    
    @staticmethod
    def get_transcript(url: str) -> Optional[str]:
        """
        Fetches the transcript of a YouTube video given its URL.
        Caches the transcript locally in a text file.
        
        Args:
            url: The YouTube video URL.
            
        Returns:
            The transcript text if successful, None otherwise.
        """
        video_id = extract_youtube_id(url)
        if not video_id:
            logger.error(f"Invalid YouTube URL: {url}")
            return None
            
        # Check local cache first
        cache_path = config.TRANSCRIPTS_DIR / f"{video_id}.txt"
        if cache_path.exists():
            logger.info(f"Loading transcript from cache for video: {video_id}")
            try:
                return cache_path.read_text(encoding="utf-8")
            except Exception as e:
                logger.warning(f"Failed to read cached transcript: {e}")
                
        logger.info(f"Fetching transcript from YouTube API for video: {video_id}")
        try:
            ytt_api = YouTubeTranscriptApi()
            transcript_list = ytt_api.fetch(video_id)
            transcript_text = " ".join(item.text for item in transcript_list)
            
            # Cache the transcript
            try:
                cache_path.write_text(transcript_text, encoding="utf-8")
                logger.info(f"Cached transcript for video: {video_id}")
            except Exception as e:
                logger.warning(f"Failed to cache transcript: {e}")
                
            return transcript_text
        except Exception as e:
            logger.error(f"Failed to fetch transcript from YouTube API for video {video_id}: {e}")
            return None
