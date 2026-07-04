import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from utils.logger import setup_logger
from utils.helpers import extract_youtube_id, is_valid_youtube_url
from utils.constants import (
    ERROR_INVALID_URL,
    ERROR_TRANSCRIPT_UNAVAILABLE,
    ERROR_EMBEDDING_FAILED,
    ERROR_MISSING_API_KEY,
    SUCCESS_PROCESSING
)
from services.youtube_service import YouTubeService
from services.transcript_service import TranscriptService
from services.embedding_service import EmbeddingService
from services.vector_store import VectorStoreService
from services.llm_service import LLMService
from services.rag_pipeline import RAGPipeline
from services.chat_service import ChatService

from ui.sidebar import render_sidebar
from ui.chat import render_chat_messages, get_chat_input
from ui.components import (
    show_success,
    show_error,
    show_info,
    show_processing_spinner,
    show_loading_animation
)

logger = setup_logger(__name__)

# Page configuration
st.set_page_config(
    page_title="YouTube Video Chatbot",
    page_icon="🎥",
    layout="wide"
)

# Initialize Session State
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "processed_video_id" not in st.session_state:
    st.session_state.processed_video_id = None

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

def main():
    # Render Sidebar
    youtube_url, process_clicked, clear_clicked = render_sidebar()
    
    # Handle Clear Chat
    if clear_clicked:
        st.session_state.chat_history = []
        st.rerun()
        
    # Check for API Key
    if not os.getenv("GOOGLE_API_KEY"):
        show_error(ERROR_MISSING_API_KEY)
        return
        
    # Handle Process Video
    if process_clicked:
        if not is_valid_youtube_url(youtube_url):
            show_error(ERROR_INVALID_URL)
        else:
            video_id = extract_youtube_id(youtube_url)
            
            with show_processing_spinner("Fetching and processing video transcript..."):
                # 1. Get Transcript
                raw_transcript = YouTubeService.get_transcript(youtube_url)
                
                if not raw_transcript:
                    show_error(ERROR_TRANSCRIPT_UNAVAILABLE)
                else:
                    # 2. Process Transcript (Clean & Chunk)
                    documents = TranscriptService.process_transcript(raw_transcript)
                    
                    # 3. Get Embeddings
                    try:
                        embeddings = EmbeddingService.get_embeddings()
                        
                        # 4. Create Vector Store
                        vector_store = VectorStoreService.create_vector_store(
                            documents, 
                            embeddings, 
                            video_id
                        )
                        
                        if vector_store:
                            st.session_state.vector_store = vector_store
                            st.session_state.processed_video_id = video_id
                            # Clear chat history for new video
                            st.session_state.chat_history = []
                            show_success(SUCCESS_PROCESSING)
                        else:
                            show_error(ERROR_EMBEDDING_FAILED)
                    except Exception as e:
                        logger.error(f"Failed to initialize embeddings or vector store: {e}")
                        show_error(f"{ERROR_EMBEDDING_FAILED} Details: {e}")
                        
    # Main Chat Area
    st.title("💬 Chat with YouTube Video")
    st.markdown("Ask questions about the video content, and get answers based *only* on the transcript.")
    st.markdown("---")
    
    if st.session_state.vector_store:
        # Initialize LLM and RAG Pipeline
        try:
            llm = LLMService.get_llm()
            rag_pipeline = RAGPipeline(st.session_state.vector_store, llm)
        except Exception as e:
            show_error(f"Failed to initialize LLM: {e}")
            return
            
        # Render Chat History
        render_chat_messages(st.session_state.chat_history)
        
        # Chat Input
        user_question = get_chat_input()
        
        if user_question:
            # Display user message immediately
            with st.chat_message("user"):
                st.markdown(user_question)
                
            # Generate response
            with show_loading_animation("Thinking..."):
                try:
                    response = rag_pipeline.ask(user_question, st.session_state.chat_history)
                    
                    # Add to history
                    st.session_state.chat_history.append((user_question, response))
                    
                    # Rerun to update chat history UI
                    st.rerun()
                except Exception as e:
                    show_error(f"Error generating response: {e}")
    else:
        show_info("👈 Paste a YouTube video URL in the sidebar and click **Process Video** to start chatting!")

if __name__ == "__main__":
    main()
Streamlit = True
