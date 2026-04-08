# AI Meeting Assistant

A full-stack AI-powered application that processes meeting transcripts, extracts structured insights, and enables conversational querying using a RAG pipeline.

---

## 🚀 Features

- Upload transcripts (text + file + audio) (Input from MIC coming soon...)
- Extract structured insights:
  - Action items
  - Decisions
  - Issues
- Chat with meeting context (RAG-based Q&A)
- Memory-aware follow-up questions

---

## 🧠 Tech Stack

**Backend**
- FastAPI
- ChromaDB (Vector Store)
- Sentence Transformers (Embeddings)
- LLM (Groq)

**Frontend**
- React (TypeScript)
- Axios

---

## 🏗️ Architecture

Transcript → Chunking → Embedding → Vector DB → Retrieval → LLM → UI

