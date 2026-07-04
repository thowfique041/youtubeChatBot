import streamlit as st
from utils.helpers import is_valid_youtube_url
from utils.constants import APP_TITLE, APP_ICON
import os

def render_sidebar():
    """
    Renders the Streamlit sidebar and returns user inputs and actions.
    
    Returns:
        A tuple of (youtube_url, process_clicked, clear_clicked)
    """
    with st.sidebar:
        st.title(f"{APP_ICON} {APP_TITLE}")
        st.markdown("---")
        
        # YouTube URL Input
        youtube_url = st.text_input(
            "YouTube Video URL",
            placeholder="https://www.youtube.com/watch?v=...",
            help="Paste the link to the YouTube video you want to chat with."
        )
        
        # Process Button
        process_clicked = st.button(
            "Process Video",
            type="primary",
            use_container_width=True,
            disabled=not youtube_url
        )
        
        st.markdown("---")
        
        # Clear Chat Button
        clear_clicked = st.button(
            "Clear Chat History",
            type="secondary",
            use_container_width=True
        )
        
        st.markdown("---")
        st.markdown("### Settings")
        
        # Optional: Allow user to override API key if not in env
        api_key = st.text_input(
            "Google API Key (Optional)",
            type="password",
            placeholder="Enter API key to override...",
            help="If not set, the app will use the GOOGLE_API_KEY from the environment."
        )
        
        if api_key:
            os.environ["GOOGLE_API_KEY"] = api_key
            
        st.markdown("---")
        st.markdown(
            "Built with ❤️ using Streamlit, LangChain, and Gemini."
        )
        
    return youtube_url, process_clicked, clear_clicked
Streamlit = True
