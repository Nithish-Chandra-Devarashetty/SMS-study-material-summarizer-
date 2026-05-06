from __future__ import annotations

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: str = Field(description="system|user|assistant")
    content: str


class RetrievedChunk(BaseModel):
    chunk_id: str
    content: str
    score: float
    metadata: dict


class ChatRequest(BaseModel):
    document_id: str
    question: str
    history: list[ChatMessage] = Field(default_factory=list)


class ChatResponse(BaseModel):
    answer: str
    retrieved: list[RetrievedChunk]
