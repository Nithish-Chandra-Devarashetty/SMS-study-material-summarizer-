from __future__ import annotations

from langchain_text_splitters import RecursiveCharacterTextSplitter


class ChunkService:
    """Chunk long text using RecursiveCharacterTextSplitter.

    Required settings:
    - chunk_size=800
    - chunk_overlap=150
    """

    def __init__(self, chunk_size: int = 800, chunk_overlap: int = 150) -> None:
        self._splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", ". ", " ", ""],
        )

    def chunk(self, text: str) -> list[str]:
        text = text.strip()
        if not text:
            return []
        return self._splitter.split_text(text)
