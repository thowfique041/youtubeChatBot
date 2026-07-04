from langchain_core.prompts import PromptTemplate

# Prompt to condense chat history and the latest question into a standalone question
CONDENSE_QUESTION_TEMPLATE = """Given the following conversation and a follow up question, rephrase the follow up question to be a standalone question, in its original language.

Chat History:
{chat_history}
Follow Up Input: {question}
Standalone question:"""

CONDENSE_QUESTION_PROMPT = PromptTemplate.from_template(CONDENSE_QUESTION_TEMPLATE)

# QA Prompt template that enforces answering ONLY from the transcript context
QA_TEMPLATE = """You are a helpful assistant.
Answer the question based ONLY on the provided transcript context.
If the context is insufficient or if you cannot find the answer in the context, state clearly that you do not know the answer based on the video transcript. Do NOT make up answers or use external knowledge.

Context:
{context}

Question: {question}

Answer:"""

QA_PROMPT = PromptTemplate(
    template=QA_TEMPLATE,
    input_variables=["context", "question"]
)
