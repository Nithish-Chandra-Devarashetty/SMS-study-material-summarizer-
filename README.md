# Study Material Assistant (RAG)

Production-style AI-powered study material assistant using a RAG pipeline.

## Features

- Upload PDFs / DOCX / PPTX
- Text extraction + cleaning
- Recursive chunking (chunk size 800, overlap 150)
- Embeddings: `text-embedding-3-small`
- Vector DB: ChromaDB (persisted locally)
- Summary + topics/subtopics extraction
- Chat grounded in retrieved chunks (shows retrieved context for transparency)
- Chat history persisted in browser localStorage

## Tech Stack

### Backend
- FastAPI (async endpoints)
- LangChain + OpenAI
- ChromaDB
- PyMuPDF, python-docx, python-pptx

### Frontend
- React + Vite
- TailwindCSS
- React Router
- Axios

## Project structure

- `backend/` FastAPI app
- `frontend/` React app

## Setup

### 1) Backend

Create `.env`:
- Copy `backend/.env.example` to `backend/.env`
- Set `OPENAI_API_KEY`

Run:

```powershell
cd d:\rag\backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

OpenAPI docs: http://localhost:8000/docs

### 2) Frontend

Create `.env`:
- Copy `frontend/.env.example` to `frontend/.env`

Run:

```powershell
cd d:\rag\frontend
npm install
npm run dev
```

Open UI: http://localhost:5173

## API

### `POST /api/documents/upload`
Multipart form-data:
- `file`: PDF/DOCX/PPTX

Returns:
- `document_id`, `summary`, `topics`, `chunks_indexed`...

### `POST /api/chat`
JSON body:
- `document_id`
- `question`
- `history`: list of `{role, content}`

Returns:
- `answer`
- `retrieved`: chunks + metadata + scores

## Notes

- This code is structured for future vector DB migration (e.g., to Qdrant) by keeping vectorstore usage isolated in `backend/app/rag/vectorstore.py`.
- OCR is not enabled yet, but `DocumentProcessor` is structured so PDF page-level OCR can be added later.
