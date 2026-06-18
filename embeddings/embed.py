from langchain_huggingface import HuggingFaceEmbeddings
# lets create embeddings and vector store

def get_embeddings():
    embedding_model = HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")
    return embedding_model
