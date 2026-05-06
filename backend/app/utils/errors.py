from __future__ import annotations

from fastapi import HTTPException


class AppError(Exception):
    """Base application error."""


class UnsupportedFileType(AppError):
    pass


class ProcessingError(AppError):
    pass


def http_error(status: int, message: str) -> HTTPException:
    return HTTPException(status_code=status, detail=message)
