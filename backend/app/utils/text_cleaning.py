from __future__ import annotations

import re

from bs4 import BeautifulSoup


_whitespace_re = re.compile(r"[ \t\f\v]+")
_newlines_re = re.compile(r"\n{3,}")


def clean_text(text: str) -> str:
    """Basic text cleaning pipeline.

    Keeps it conservative to avoid losing meaning.
    - Strip HTML if present
    - Normalize whitespace
    - Collapse excessive newlines
    """

    if not text:
        return ""

    # Strip HTML-ish content
    if "<" in text and ">" in text:
        try:
            text = BeautifulSoup(text, "html.parser").get_text(" ")
        except Exception:
            pass

    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = _whitespace_re.sub(" ", text)
    text = _newlines_re.sub("\n\n", text)
    return text.strip()
