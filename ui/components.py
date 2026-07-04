import streamlit as st

def show_success(message: str):
    """Displays a success message."""
    st.success(message)

def show_error(message: str):
    """Displays an error message."""
    st.error(message)

def show_info(message: str):
    """Displays an info message."""
    st.info(message)

def show_processing_spinner(message: str = "Processing video transcript..."):
    """Returns a spinner context manager."""
    return st.spinner(message)

def show_loading_animation(message: str = "Thinking..."):
    """Returns a spinner context manager for LLM response generation."""
    return st.spinner(message)
Streamlit = True
