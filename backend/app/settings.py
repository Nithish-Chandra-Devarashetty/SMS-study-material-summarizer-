from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    openai_api_key: str = ""
    openai_base_url: str | None = None
    openai_chat_model: str = "gpt-4.1"
    openai_embed_model: str = "text-embedding-3-small"

    app_env: str = "dev"
    cors_origins: str = "http://localhost:5173"

    upload_dir: str = "./data/uploads"
    chroma_dir: str = "./data/chroma"
    chroma_collection: str = "study_material_chunks"

    top_k: int = 5
    max_context_chars: int = 12000
