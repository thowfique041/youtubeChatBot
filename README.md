# YouTube Video Chatbot

A production-ready, modular Streamlit application that allows users to chat with any YouTube video using Retrieval-Augmented Generation (RAG) powered by LangChain and Google Gemini.

## Features
- **YouTube Transcript Extraction**: Automatically downloads and caches transcripts.
- **Text Cleaning & Chunking**: Cleans transcripts and splits them using `RecursiveCharacterTextSplitter`.
- **Vector Database**: Uses FAISS to store and retrieve transcript embeddings locally.
- **Conversational Memory**: Remembers chat history for context-aware follow-up questions.
- **Streamlit UI**: Clean, ChatGPT-like user interface with sidebar controls.

## Architecture
```
project/
├── app.py                  # Streamlit main entrypoint
├── config.py               # Centralized configuration & settings
├── requirements.txt        # Project dependencies
├── .env.example            # Environment variables template
├── README.md               # Project documentation
├── services/               # Core business logic
│   ├── youtube_service.py
│   ├── transcript_service.py
│   ├── embedding_service.py
│   ├── vector_store.py
│   ├── llm_service.py
│   ├── rag_pipeline.py
│   └── chat_service.py
├── utils/                  # Utility functions
│   ├── helpers.py
│   ├── text_cleaner.py
│   ├── logger.py
│   └── constants.py
├── prompts/                # System prompt templates
│   └── prompt.py
├── ui/                     # UI components
│   ├── sidebar.py
│   ├── chat.py
│   └── components.py
└── data/                   # Local storage for cache and DBs
    ├── transcripts/
    └── vectordb/
```

## Installation

1. Clone the repository and navigate to the project directory.
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up environment variables:
   ```bash
   cp .env.example .env
   ```
   Open `.env` and add your `GOOGLE_API_KEY`.

## Running the App

Start the Streamlit application:
```bash
streamlit run app.py
```

## Troubleshooting
- **Transcript Unavailable**: Ensure the video has captions/transcripts enabled. Auto-generated captions are supported.
- **API Key Errors**: Double-check that your `GOOGLE_API_KEY` is correctly set in `.env` or overridden in the sidebar.
