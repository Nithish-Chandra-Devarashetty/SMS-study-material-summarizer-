from __future__ import annotations

import json

from app.rag.client_factory import get_chat_model
from app.rag.prompts import TOPICS_PROMPT


class TopicExtractor:
    async def extract(self, content: str) -> list[dict]:
        llm = get_chat_model()
        msg = TOPICS_PROMPT.format(content=content)
        resp = await llm.ainvoke(msg)
        text = str(resp.content).strip()

        # Best-effort JSON parsing (model is instructed to return strict JSON).
        try:
            payload = json.loads(text)
            topics = payload.get("topics", []) if isinstance(payload, dict) else []
            if isinstance(topics, list):
                return topics
        except Exception:
            pass

        return []
