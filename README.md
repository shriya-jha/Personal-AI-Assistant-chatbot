# 🤖 Personal AI Assistant (LLaMA3)

A ChatGPT-like personal AI assistant built using:

- **LLaMA3** (via Ollama)
- **LangChain (LCEL + RunnableWithMessageHistory)**
- **Gradio** for chat UI
- **Python 3.11 + UV**

This project demonstrates modern GenAI engineering practices:
- Explicit memory management
- Modular architecture
- Local LLM execution (no cloud dependency)

---

## 🧠 Architecture Overview

Gradio UI 
|
LangChain (LCEL)
|
Ollama (LLaMA3)

## 📁 Project Structure

src/personal_ai_assistant/

├── llm/ # LLM clients (Ollama)

├── chains/ # LangChain logic + memory

├── ui/ # Gradio UI

├── config/ # Prompts and settings

└── main.py


---

## ⚙️ Prerequisites

- Ubuntu
- PowerShell (pwsh)
- Ollama installed
- Python 3.11 (managed via UV)

---

## 🚀 Setup Instructions

### 1️⃣ Install Ollama & Pull Model


curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3


2️⃣ Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh

3️⃣ Run the Application
uv run python src/personal_ai_assistant/main.py

Open:

http://localhost:7860

📓 Notebooks

04_llama3_chat_core.ipynb — Core LangChain chatbot logic
05_gradio_chat_ui.ipynb — ChatGPT-like UI

🛣️ Roadmap

 Streaming responses
 Tool calling
 RAG (documents + embeddings)
 Persistent memory (SQLite)
 Authentication
 Docker support
 
