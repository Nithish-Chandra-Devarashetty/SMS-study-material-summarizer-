from __future__ import annotations

import os
from dataclasses import dataclass

import fitz  # PyMuPDF
from docx import Document as DocxDocument
from pptx import Presentation

from app.utils.errors import UnsupportedFileType, ProcessingError


@dataclass
class ExtractedText:
    full_text: str
    pages: list[tuple[int, str]]  # (page_number, text)


class DocumentProcessor:
    """Extract text from supported document types.

    OCR-ready note:
    - PDF image-only pages will have very little extracted text.
    - This module is intentionally structured so OCR can be added per page later.
    """

    def extract(self, path: str) -> ExtractedText:
        ext = os.path.splitext(path)[1].lower()
        if ext == ".pdf":
            return self._extract_pdf(path)
        if ext == ".docx":
            return self._extract_docx(path)
        if ext in {".pptx", ".ppt"}:
            return self._extract_pptx(path)
        raise UnsupportedFileType(f"Unsupported file type: {ext}")

    def _extract_pdf(self, path: str) -> ExtractedText:
        try:
            doc = fitz.open(path)
            pages: list[tuple[int, str]] = []
            for i in range(doc.page_count):
                page = doc.load_page(i)
                text = page.get_text("text") or ""
                pages.append((i + 1, text))
            full = "\n\n".join([t for _, t in pages]).strip()
            return ExtractedText(full_text=full, pages=pages)
        except Exception as e:
            raise ProcessingError(f"PDF extraction failed: {e}")

    def _extract_docx(self, path: str) -> ExtractedText:
        try:
            doc = DocxDocument(path)
            text = "\n".join([p.text for p in doc.paragraphs if p.text])
            return ExtractedText(full_text=text.strip(), pages=[(1, text)])
        except Exception as e:
            raise ProcessingError(f"DOCX extraction failed: {e}")

    def _extract_pptx(self, path: str) -> ExtractedText:
        try:
            pres = Presentation(path)
            pages: list[tuple[int, str]] = []
            for idx, slide in enumerate(pres.slides):
                lines: list[str] = []
                for shape in slide.shapes:
                    if hasattr(shape, "text"):
                        t = (shape.text or "").strip()
                        if t:
                            lines.append(t)
                slide_text = "\n".join(lines)
                pages.append((idx + 1, slide_text))
            full = "\n\n".join([t for _, t in pages]).strip()
            return ExtractedText(full_text=full, pages=pages)
        except Exception as e:
            raise ProcessingError(f"PPTX extraction failed: {e}")
