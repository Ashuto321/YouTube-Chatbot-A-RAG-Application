from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from retrievers.retriever import get_retriever
from langchain_core.output_parsers import StrOutputParser
from chains.chain1 import get_parallel_chain
from loaders.youtube_trans import get_transcript
from LLM.OpenRouter import get_model
from splitter.text_splitter import get_chunks
from embeddings.embed import get_embeddings
from vectorstores.faiss_store import get_vector
from retrievers.retriever import get_retriever

load_dotenv()

# indexing 
video_id="VHygTMF98Rw"
transcript = get_transcript(video_id)

# text_chunking
chunks = get_chunks(transcript)

# embedding
embedding_model = get_embeddings()

# vector_store
vector_store = get_vector(chunks, embedding_model)
# vector_id = vector_store.index_to_docstore_id
# # print(vector_id)


retriever = get_retriever(vector_store)

# Augumentation---------------------------------------------------------
LLM_Model = get_model()

prompt = PromptTemplate(
    template = """
    You are a song expert who can translate any song in any langauge
    answer only from the transcript which is generated
    if the context is no sufficient then just tell i dont have any info on this
    
    {context}
    
    Question : {question}
    """,
    input_variables=["context","question"]
)

question = "what is this song about?"

retrived_doc = retriever.invoke(question)

# print(retrived_doc)

#in the retrieved doc im getting the chunks in jsom format lets joine it into a single

context_text = "\n\n".join(doc.page_content for doc in retrived_doc)

# print(context_text)

final_report = prompt.invoke({"context": context_text, "question": question})

# Generation---------------------------------------------------------------
answer = LLM_Model.invoke(final_report)

# print(answer.content)

# now as yu see we are giving 3 invoke calls all together which is not a good paractice 


parser = StrOutputParser()

parallel_chain = get_parallel_chain(retriever)

main_chain = parallel_chain | prompt | LLM_Model | parser

response = main_chain.invoke("Is this an indian song if not then what is this about")

print(response)

main_chain.get_graph().print_ascii()