from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.models.chat_models import ChatRequest, ChatResponse
from app.rag.qa_pipeline import answer_question

router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest) -> ChatResponse:
    if not req.document_id:
        raise HTTPException(status_code=400, detail="document_id is required")
    if not req.question.strip():
        raise HTTPException(status_code=400, detail="question is required")

    return await answer_question(req)
