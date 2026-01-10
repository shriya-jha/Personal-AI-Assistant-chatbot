import gradio as gr
from personal_ai_assistant.chains.chat_chain import build_chatbot

chatbot = build_chatbot()

def chat(message, history):
    response = chatbot.invoke(
        {"input": message},
        config={"configurable": {"session_id": "notebook-user"}}
    )

    history = history or []

    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": response.content})

    return history


with gr.Blocks() as demo:
    gr.Markdown("# 🤖 Personal AI Assistant (LLaMA3)")

    chatbot_ui = gr.Chatbot(height=400)
    msg = gr.Textbox(placeholder="Type your message...")
    clear = gr.Button("Clear")

    msg.submit(chat, [msg, chatbot_ui], chatbot_ui)
    clear.click(lambda: [], None, chatbot_ui)

demo.launch()
