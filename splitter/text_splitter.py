from langchain_text_splitters import RecursiveCharacterTextSplitter
# lets make chunks 

def get_chunks(transcript):
    
    splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=20)
    
    chunks = splitter.create_documents([transcript]) 
    
    return chunks