from __future__ import annotations

from langchain_core.documents import Document

from app.models.document_models import DocumentIngestResponse, Topic
from app.services.chunk_service import ChunkService
from app.services.document_processor import DocumentProcessor
from app.services.embedding_service import EmbeddingService
from app.services.summarizer_service import SummarizerService
from app.services.topic_extractor import TopicExtractor
from app.services.upload_service import StoredUpload
from app.utils.text_cleaning import clean_text


async def ingest_document(stored: StoredUpload) -> DocumentIngestResponse:
    """Full ingest pipeline. This is the heart of the RAG flow."""

    processor = DocumentProcessor()
    extracted = processor.extract(stored.saved_path)
    cleaned_pages = [(p, clean_text(t)) for p, t in extracted.pages]

    # Chunk per page when possible so we can keep page_number metadata.
    chunker = ChunkService(chunk_size=800, chunk_overlap=150)
    docs: list[Document] = []
    chunk_id = 0

    for page_number, page_text in cleaned_pages:
        for chunk in chunker.chunk(page_text):
            chunk_id += 1
            docs.append(
                Document(
                    page_content=chunk,
                    metadata={
                        "document_id": stored.document_id,
                        "filename": stored.filename,
                        "chunk_id": str(chunk_id),
                        "page_number": page_number,
                        "upload_timestamp": stored.upload_timestamp,
                    },
                )
            )

    embedder = EmbeddingService()
    await embedder.add_documents(docs)

    # Use a capped amount of cleaned text for summary/topics.
    cleaned_full = clean_text(extracted.full_text)
    model_input = cleaned_full[:20000]

    summarizer = SummarizerService()
    topic_extractor = TopicExtractor()

    summary = await summarizer.summarize(model_input)
    raw_topics = await topic_extractor.extract(model_input)

    topics: list[Topic] = []
    for t in raw_topics:
        if isinstance(t, dict) and t.get("title"):
            topics.append(Topic(title=str(t["title"]), subtopics=[str(s) for s in t.get("subtopics", [])][:10]))

    return DocumentIngestResponse(
        document_id=stored.document_id,
        filename=stored.filename,
        upload_timestamp=stored.upload_timestamp,
        summary=summary,
        topics=topics,
        chunks_indexed=len(docs),
    )
