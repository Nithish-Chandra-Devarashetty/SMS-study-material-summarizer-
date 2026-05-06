from __future__ import annotations

import os
from functools import lru_cache

from langchain_community.vectorstores import Chroma

from app.rag.client_factory import get_embeddings, get_settings


@lru_cache
def get_vectorstore() -> Chroma:
    settings = get_settings()
    os.makedirs(settings.chroma_dir, exist_ok=True)

    return Chroma(
        collection_name=settings.chroma_collection,
        embedding_function=get_embeddings(),
        persist_directory=settings.chroma_dir,
    )
