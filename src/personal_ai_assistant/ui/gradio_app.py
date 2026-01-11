import gradio as gr
from personal_ai_assistant.chains.chat_chain import build_chatbot

chatbot = build_chatbot()

def chat(message, history):
    history.append({
        "role": "user",
        "content": message
    })

    # 2️⃣ Add empty assistant message (placeholder)
    history.append({
        "role": "assistant",
        "content": ""
    })
    response_text = ""
    for chunk in chatbot.stream(
        {"input": message},
        config={"configurable": {"session_id": "notebook-user"}}
    ):
        if chunk.content:
            response_text+=chunk.content
            history[-1]["content"] = (response_text)
            yield history,history, ""



def launch_ui():
    with gr.Blocks() as demo:
        gr.Markdown("# 🤖 Personal AI Assistant (LLaMA3)")

        chatbot_ui = gr.Chatbot(height=400)
        msg = gr.Textbox(placeholder="Type your message...")
        clear = gr.Button("Clear")

        msg.submit(
            chat,
            [msg, chatbot_ui],
            [chatbot_ui, chatbot_ui,msg])
        clear.click(lambda: [], None, chatbot_ui)

    demo.launch()
