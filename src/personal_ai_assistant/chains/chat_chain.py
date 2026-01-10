from langchain_core.runnables.history import RunnableWithMessageHistory
from personal_ai_assistant.llm.ollama_client import get_llm
from personal_ai_assistant.config.prompt import get_prompt
from personal_ai_assistant.chains.session_memory import get_session_history

def build_chatbot():
    chain = get_prompt() | get_llm()

    return RunnableWithMessageHistory(
        chain,
        get_session_history,
        input_messages_key="input",
        history_messages_key="history"
    )