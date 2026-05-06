from __future__ import annotations

from fastapi import APIRouter, File, UploadFile, HTTPException

from app.models.document_models import DocumentIngestResponse
from app.services.upload_service import UploadService
from app.rag.ingest_pipeline import ingest_document

router = APIRouter(tags=["documents"])


@router.post("/documents/upload", response_model=DocumentIngestResponse)
async def upload_document(file: UploadFile = File(...)) -> DocumentIngestResponse:
    """Upload a document and run the full ingest pipeline.

    Pipeline steps:
    1) Save upload
    2) Extract + clean text
    3) Chunk
    4) Embed + store in Chroma
    5) Summarize + extract topics

    Returns a document_id which is used for chat & retrieval.
    """

    if not file.filename:
        raise HTTPException(status_code=400, detail="Missing filename")

    upload_service = UploadService()
    stored = await upload_service.save_upload(file)

    result = await ingest_document(stored)
    return result
