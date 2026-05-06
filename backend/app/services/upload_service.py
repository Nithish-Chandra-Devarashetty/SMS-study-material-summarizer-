from __future__ import annotations

import os
import uuid
from dataclasses import dataclass

from fastapi import UploadFile

from app.settings import Settings
from app.utils.time_utils import utc_now_iso


@dataclass
class StoredUpload:
    document_id: str
    filename: str
    content_type: str | None
    saved_path: str
    upload_timestamp: str


class UploadService:
    def __init__(self) -> None:
        self._settings = Settings()
        os.makedirs(self._settings.upload_dir, exist_ok=True)

    async def save_upload(self, file: UploadFile) -> StoredUpload:
        document_id = str(uuid.uuid4())
        safe_name = os.path.basename(file.filename)
        upload_timestamp = utc_now_iso()

        _, ext = os.path.splitext(safe_name)
        ext = ext.lower()
        target_name = f"{document_id}{ext}"
        target_path = os.path.join(self._settings.upload_dir, target_name)

        # Stream to disk
        with open(target_path, "wb") as f:
            while True:
                chunk = await file.read(1024 * 1024)
                if not chunk:
                    break
                f.write(chunk)

        return StoredUpload(
            document_id=document_id,
            filename=safe_name,
            content_type=file.content_type,
            saved_path=target_path,
            upload_timestamp=upload_timestamp,
        )
