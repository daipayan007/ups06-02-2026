# import pandas as pd
# from langchain_ollama import OllamaEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain_core.documents import Document


# def build_index():
#     df = pd.read_csv("load.csv")

#     docs = []
#     for _, row in df.iterrows():
#         print('I am Evil')
#         content = " | ".join([f"{col}: {row[col]}" for col in df.columns])
#         docs.append(Document(page_content=content))

#     embeddings = OllamaEmbeddings(model="nomic-embed-text")
#     vectorstore = FAISS.from_documents(docs, embeddings)

#     vectorstore.save_local("csv_vectors")
#     print("✅ Vector index built successfully")


# if __name__ == "__main__":
#     build_index()

import pandas as pd
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from tqdm import tqdm   # <-- add this


def build_index():
    df = pd.read_csv("load1.csv")

    docs = []
    # Wrap the iteration with tqdm to show progress
    for _, row in tqdm(df.iterrows(), total=len(df), desc="Indexing rows"):
        content = " | ".join([f"{col}: {row[col]}" for col in df.columns])
        docs.append(Document(page_content=content))

    print("✅ Documents prepared, now embedding...")

    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    print('Model successfully loaded')
    # You can also wrap embedding with tqdm if you want row-level feedback
    vectorstore = FAISS.from_documents(docs, embeddings)
    
    vectorstore.save_local("csv_vectors")
    print("✅ Vector index built successfully")


if __name__ == "__main__":
    build_index()