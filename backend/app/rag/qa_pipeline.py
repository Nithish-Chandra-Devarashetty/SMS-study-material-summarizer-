from __future__ import annotations

from langchain_core.messages import SystemMessage, HumanMessage

from app.models.chat_models import ChatRequest, ChatResponse, RetrievedChunk
from app.rag.client_factory import get_chat_model, get_settings
from app.rag.prompts import QA_SYSTEM_PROMPT, QA_USER_PROMPT
from app.services.retrieval_service import RetrievalService


def _format_context(chunks: list[RetrievedChunk], max_chars: int) -> str:
    parts: list[str] = []
    total = 0
    for c in chunks:
        block = (
            f"[chunk:{c.chunk_id}] (page {c.metadata.get('page_number')}, score {c.score:.3f})\n"
            f"{c.content.strip()}\n"
        )
        if total + len(block) > max_chars:
            break
        parts.append(block)
        total += len(block)
    return "\n---\n".join(parts)


async def answer_question(req: ChatRequest) -> ChatResponse:
    settings = get_settings()

    retrieval = RetrievalService()
    results = await retrieval.similar_chunks(req.document_id, req.question, k=settings.top_k)

    retrieved: list[RetrievedChunk] = []
    for r in results:
        md = r.metadata
        retrieved.append(
            RetrievedChunk(
                chunk_id=str(md.get("chunk_id", "")),
                content=r.content,
                score=r.score,
                metadata=md,
            )
        )

    context = _format_context(retrieved, max_chars=settings.max_context_chars)

    llm = get_chat_model()
    messages = [SystemMessage(content=QA_SYSTEM_PROMPT)]

    # Keep chat history, but it's not the source of truth. Context is.
    for m in req.history[-10:]:
        if m.role == "user":
            messages.append(HumanMessage(content=m.content))
        elif m.role == "assistant":
            messages.append(HumanMessage(content=f"Assistant previously said: {m.content}"))

    messages.append(HumanMessage(content=QA_USER_PROMPT.format(question=req.question, context=context)))

    resp = await llm.ainvoke(messages)
    answer = str(resp.content).strip()

    return ChatResponse(answer=answer, retrieved=retrieved)
