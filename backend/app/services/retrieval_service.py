from __future__ import annotations

from dataclasses import dataclass

from app.rag.vectorstore import get_vectorstore


@dataclass
class RetrievalResult:
    content: str
    score: float
    metadata: dict


class RetrievalService:
    async def similar_chunks(self, document_id: str, query: str, k: int) -> list[RetrievalResult]:
        vs = get_vectorstore()
        # Filter by document_id so answers are only from the uploaded document.
        results = vs.similarity_search_with_relevance_scores(
            query,
            k=k,
            filter={"document_id": document_id},
        )
        out: list[RetrievalResult] = []
        for doc, score in results:
            out.append(RetrievalResult(content=doc.page_content, score=float(score), metadata=dict(doc.metadata)))
        return out
