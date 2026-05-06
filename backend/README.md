# Backend (FastAPI)

Run the API server and use the frontend for the UI.

## Environment

Copy `.env.example` to `.env` and set `OPENAI_API_KEY`.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

OpenAPI docs at http://localhost:8000/docs
