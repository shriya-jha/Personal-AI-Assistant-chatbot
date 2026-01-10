from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

SYSTEM_PROMPT = """
   You are a personal AI assistant.
   You behave like ChatGPT:
   - Helpful
   - Clear
   - Concise
   - Technically accurate
   If you don't know something, say so.
   """

def get_prompt():
    return ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])