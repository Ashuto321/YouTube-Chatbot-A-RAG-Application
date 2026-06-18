from langchain_community.vectorstores import FAISS

def get_vector(chunks, embedding_model):
    vector_store = FAISS.from_documents(chunks, embedding_model)
    return vector_store










