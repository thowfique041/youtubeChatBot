import streamlit as st
from typing import List, Tuple

def render_chat_messages(chat_history: List[Tuple[str, str]]):
    """
    Renders the chat history in a ChatGPT-like style.
    
    Args:
        chat_history: List of (user_msg, ai_msg) tuples.
    """
    for user_msg, ai_msg in chat_history:
        # User message
        with st.chat_message("user"):
            st.markdown(user_msg)
            
        # AI message
        with st.chat_message("assistant"):
            st.markdown(ai_msg)

def get_chat_input() -> str:
    """
    Renders the chat input box and returns the user's input.
    
    Returns:
        The text entered by the user, or empty string.
    """
    return st.chat_input("Ask a question about the video...")
Streamlit = True
