from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS

class CSVRetriever:
    def __init__(self):
        self.embeddings = OllamaEmbeddings(model="nomic-embed-text")
        self.vectorstore = FAISS.load_local(
            "csv_vectors",
            self.embeddings,
            allow_dangerous_deserialization=True
        )

    def retrieve(self, query: str, k: int = 3):
        return self.vectorstore.similarity_search(query, k=k)
