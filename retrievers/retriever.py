# Retriever--------------------------------------------------------------
def get_retriever(vector_store):
    retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k":2})
    
    return retriever

# lets test it
# test_1 = retriever.invoke("da dum la da")
# print(test_1)