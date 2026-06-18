from langchain_core.runnables import RunnableLambda, RunnableParallel, RunnablePassthrough

def get_parallel_chain(retriever):
    # creating the labda function we want for the format doc
    def format_text(retrived_doc):
        context_text = "\n\n".join(doc.page_content for doc in retrived_doc)
        return context_text
    # now we will create a chaining

    parallel_chain = RunnableParallel({
        "context": retriever | RunnableLambda(format_text),
        "question": RunnablePassthrough()
    })
    
    return parallel_chain