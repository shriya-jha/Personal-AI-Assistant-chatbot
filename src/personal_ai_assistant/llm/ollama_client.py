from langchain_ollama import ChatOllama

def get_llm():
    return ChatOllama(
    model = "llama3",
    temprature = 0.1,
    streaming = True
)



