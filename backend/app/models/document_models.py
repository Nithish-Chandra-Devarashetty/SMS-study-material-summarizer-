from __future__ import annotations

from pydantic import BaseModel, Field


class Topic(BaseModel):
    title: str
    subtopics: list[str] = Field(default_factory=list)


class DocumentIngestResponse(BaseModel):
    document_id: str
    filename: str
    upload_timestamp: str
    summary: str
    topics: list[Topic]
    chunks_indexed: int
