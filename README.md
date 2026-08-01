# 📄 Interactive PDF Chatbot (RAG)

An AI-powered PDF chatbot built with **LangChain**, **Ollama**, **Hugging Face Embeddings**, **FAISS**, and **Streamlit**.

The application allows users to upload PDF documents and ask natural language questions. It retrieves relevant information from the document and generates accurate answers using a local Large Language Model (LLM) running through Ollama.

---

## Features

- Upload any PDF document
- Ask questions in natural language
- Retrieval-Augmented Generation (RAG)
- Local LLM using Ollama (Llama 3.2)
- FAISS vector database
- Hugging Face sentence embeddings
- Streamlit web interface
- Runs completely offline (after model download)

---

## Tech Stack

- Python
- Streamlit
- LangChain
- Ollama
- Llama 3.2
- Hugging Face Embeddings
- FAISS
- PyPDF
- Docker (coming soon)

---

##  Project Structure

```
pdf-chatbot-rag/
│
├── app.py
├── rag.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── README.md
├── .env.example
├── .gitignore
├── uploads/
└── vectorstore/
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/amossimiyu98-prog/pdf-chatbot-rag.git

cd pdf-chatbot-rag
```

### Create virtual environment

Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

Linux / WSL

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🦙 Install Ollama

Download:

https://ollama.com/download

Pull the model:

```bash
ollama pull llama3.2
```

Start Ollama

```bash
ollama serve
```

---

## Run the application

```bash
streamlit run app.py
```

---

## Example Questions

- Summarize this document.
- What is the objective of the report?
- Who authored this PDF?
- What recommendations are given?
- Explain Chapter 3.

---

## Screenshots

(Add screenshots here later.)

---

## Future Improvements

- Chat history
- Multiple PDF support
- Source citations
- Docker deployment
- Dark mode
- Cloud deployment

---

## Author

**Amos Simiyu**

GitHub:

https://github.com/amossimiyu98-prog

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.