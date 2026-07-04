from typing import List, Tuple, Dict, Any
from langchain_core.vectorstores import VectorStore
from langchain_core.language_models import BaseChatModel
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from prompts.prompt import CONDENSE_QUESTION_PROMPT, QA_PROMPT
from utils.logger import setup_logger
import config

logger = setup_logger(__name__)

class RAGPipeline:
    """
    Service to construct and execute the RAG pipeline with chat history.
    """
    
    def __init__(self, vector_store: VectorStore, llm: BaseChatModel):
        self.vector_store = vector_store
        self.llm = llm
        self.retriever = self.vector_store.as_retriever(
            search_type="similarity",
            search_kwargs={"k": config.TOP_K}
        )
        self.chain = self._build_chain()
        
    def _format_chat_history(self, chat_history: List[Tuple[str, str]]) -> str:
        """Formats the list of chat history tuples into a string."""
        buffer = []
        for human, ai in chat_history:
            buffer.append(f"Human: {human}")
            buffer.append(f"AI: {ai}")
        return "\n".join(buffer)
        
    def _get_standalone_question(self, input_dict: Dict[str, Any]) -> str:
        """Generates a standalone question using chat history if present."""
        chat_history = input_dict.get("chat_history", [])
        question = input_dict.get("question", "")
        
        if not chat_history:
            return question
            
        logger.info("Condensing question with chat history...")
        formatted_history = self._format_chat_history(chat_history)
        condense_chain = CONDENSE_QUESTION_PROMPT | self.llm | StrOutputParser()
        
        try:
            standalone_q = condense_chain.invoke({
                "chat_history": formatted_history,
                "question": question
            })
            logger.info(f"Standalone question: {standalone_q}")
            return standalone_q
        except Exception as e:
            logger.error(f"Failed to condense question: {e}")
            return question
            
    @staticmethod
    def _format_docs(docs: List[Any]) -> str:
        """Formats retrieved documents into a single context string."""
        return "\n\n".join(doc.page_content for doc in docs)
        
    def _build_chain(self):
        """Builds the LCEL RAG chain."""
        # Step 1: Generate standalone question
        standalone_question = RunnableLambda(self._get_standalone_question)
        
        # Step 2: Retrieve documents based on standalone question
        retrieved_docs = standalone_question | self.retriever
        
        # Step 3: Combine context and question
        context_and_question = {
            "context": retrieved_docs | RunnableLambda(self._format_docs),
            "question": standalone_question
        }
        
        # Step 4: Generate final answer
        return context_and_question | QA_PROMPT | self.llm | StrOutputParser()
        
    def ask(self, question: str, chat_history: List[Tuple[str, str]]) -> str:
        """
        Invokes the RAG chain to answer a question.
        
        Args:
            question: The user's question.
            chat_history: List of (user_msg, ai_msg) tuples.
            
        Returns:
            The LLM's response.
        """
        logger.info(f"Invoking RAG chain for question: {question}")
        try:
            response = self.chain.invoke({
                "question": question,
                "chat_history": chat_history
            })
            return response
        except Exception as e:
            logger.error(f"Error in RAG pipeline: {e}")
            raise e
Streamlit = True
