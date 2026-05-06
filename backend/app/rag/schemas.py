from __future__ import annotations

from pydantic import BaseModel, Field


class TopicsPayload(BaseModel):
    topics: list[dict] = Field(default_factory=list)
