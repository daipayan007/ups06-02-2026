# # import pandas as pd
# # from langchain_ollama import OllamaLLM
# # from langchain_core.prompts import PromptTemplate

# # def ask_agent(question: str) -> str:
# #     # Load CSV
# #     df = pd.read_csv("load.csv")

# #     # Convert CSV to text
# #     csv_text = df.to_string(index=False)

# #     # Local Ollama model (CORRECT)
# #     llm = OllamaLLM(model="llama3")

# #     prompt = PromptTemplate(
# #         input_variables=["question"],
# #         template="""
# # You are an AI assistant.

# # Rules:
# # - Answer ONLY using the CSV data provided.
# # - Match rows and columns carefully.
# # - If the answer is not present, say exactly: "Data not found".

# # CSV Data:
# # {csv_data}

# # Question:
# # {question}

# # Answer:
# # """
# #     )

# #     full_prompt = prompt.format(
# #         csv_data=csv_text,
# #         question=question
# #     )

# #     return llm.invoke(full_prompt)
# from langchain_ollama import OllamaLLM, OllamaEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain_core.prompts import PromptTemplate
# import streamlit as st

# # def ask_agent(question: str) -> str:
# #     embeddings = OllamaEmbeddings(model="nomic-embed-text")
# #     vectorstore = FAISS.load_local(
# #         "csv_vectors",
# #         embeddings,
# #         allow_dangerous_deserialization=True
# #     )

# #     # 🔍 semantic search
# #     docs = vectorstore.similarity_search(question, k=3)

# #     if not docs:
# #         return "Data not found"

# #     context = "\n".join([doc.page_content for doc in docs])

# #     llm = OllamaLLM(model="llama3",
# #     temperature=0.2
# #     )


# #     prompt = PromptTemplate(
# #         input_variables=["context", "question"],
# #         template="""
# # You are an AI assistant.

# # Rules:
# # - Answer ONLY using the context provided.
# # - If the answer is not present, say exactly: "Data not found".

# # Context:
# # {context}

# # Question:
# # {question}

# # Answer:
# # """
# #     )

# #     return llm.invoke(
# #         prompt.format(context=context, question=question)
# #     )

# def detect_intent(question: str, llm) -> str:
#     prompt = f"""
# Classify the user message into ONE of the following categories:
# - GREETING
# - DATA_QUESTION

# User message:
# "{question}"

# Reply with only one word: GREETING or DATA_QUESTION
# """
#     return llm.invoke(prompt).strip().upper()

# def ask_agent(question: str) -> str:
#     if is_greeting(question):
#         return "Hello! 👋 How can I help you with the data?"
#     embeddings = OllamaEmbeddings(model="nomic-embed-text")
#     vectorstore = FAISS.load_local(
#         "csv_vectors",
#         embeddings,
#         allow_dangerous_deserialization=True
#     )

#     docs = vectorstore.similarity_search(question, k=3)

#     if not docs:
#         print("No documents retrieved")
#         return "Data not found"

#     # 🔍 PRINT RETRIEVER OUTPUT
#     st.write("### 🔍 Retriever Output")

#     for i, doc in enumerate(docs, start=1):
#         st.code(doc.page_content)
        

#     context = "\n".join([doc.page_content for doc in docs])

#     llm = OllamaLLM(model="llama3", temperature=0.2)

#     prompt = PromptTemplate(
#         input_variables=["context", "question"],
#         template="""
# You are an AI assistant.

# Rules:
# - Answer ONLY using the context provided.
# - If the answer is not present, say exactly: "Data not found".

# Context:
# {context}

# Question:
# {question}

# Answer:
# """
#     )

#     answer = llm.invoke(
#         prompt.format(context=context, question=question)
#     )

#     return answer

from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from retriver import CSVRetriever


def detect_intent(question: str, llm) -> str:
    prompt = f"""
Classify the user message into ONE of the following categories:
- GREETING
- DATA_QUESTION

User message:
"{question}"

Reply with only one word: GREETING or DATA_QUESTION
"""
    return llm.invoke(prompt).strip().upper()


def ask_agent(question: str) -> str:
    llm = OllamaLLM(model="llama3", temperature=0.2)

    # 🧠 Intent detection
    intent = detect_intent(question, llm)

    # 👋 Greeting path
    if intent == "GREETING":
        return llm.invoke(
            "Reply politely and friendly to the user's greeting."
        )

    # 📊 Data question path
    retriever = CSVRetriever()
    docs = retriever.retrieve(question, k=3)

    if not docs:
        return "❌ I could not find relevant data in the CSV."

    context = "\n\n".join(
        f"Chunk {i+1}:\n{doc.page_content}"
        for i, doc in enumerate(docs)
    )

    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template="""
You are a helpful data assistant.

Rules:
- Answer ONLY using the provided context.
- If the context does not contain the answer, say you don't know.

Context:
{context}

Question:
{question}

Answer:
"""
    )

    return llm.invoke(
        prompt.format(context=context, question=question)
    )

