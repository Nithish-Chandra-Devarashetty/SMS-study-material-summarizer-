from __future__ import annotations

from app.rag.client_factory import get_chat_model
from app.rag.prompts import SUMMARY_PROMPT


class SummarizerService:
    async def summarize(self, content: str) -> str:
        llm = get_chat_model()
        msg = SUMMARY_PROMPT.format(content=content)
        resp = await llm.ainvoke(msg)
        return str(resp.content).strip()
