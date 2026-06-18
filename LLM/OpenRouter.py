from langchain_openrouter import ChatOpenRouter

def get_model():
    LLM_Model = ChatOpenRouter(model="openai/gpt-oss-120b:free", temperature=0.5)
    return LLM_Model