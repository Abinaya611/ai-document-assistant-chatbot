# DocMind: AI Document Assistant (RAG)

A web app that will let you chat with your PDFs. 

## Features
- [x] Chat with Groq LLM (FastAPI backend, plain JS frontend)
- [x] Conversation memory (history resent on every call)
- [x] Streaming replies (server-sent events)
- [x] Chat saved in localStorage and restored on reload
- [x] Markdown rendering (marked + DOMPurify)
- [ ] Multiple chats in a sidebar
- [ ] System prompt and history trimming
- [ ] PDF upload, chunking, embeddings, ChromaDB (RAG)
- [ ] Citations, "I don't know" fallback
- [ ] Hybrid search, reranker, evaluation, deployment

## Setup
1. Clone the repo and create a virtual environment: `python -m venv venv`
2. Activate it, then `pip install -r backend/requirements.txt`
3. Copy `.env.example` to `.env` and add your Groq API key
4. Run the backend: `uvicorn main:app --reload` (from the `backend` folder)
5. Open `frontend/index.html` with VS Code Live Server

## Tech stack
Python, FastAPI, Groq API, JavaScript, marked, DOMPurify