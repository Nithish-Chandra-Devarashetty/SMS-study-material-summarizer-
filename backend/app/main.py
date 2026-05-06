from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.health_routes import router as health_router
from app.routes.document_routes import router as document_router
from app.routes.chat_routes import router as chat_router
from app.settings import Settings


def create_app() -> FastAPI:
    settings = Settings()

    app = FastAPI(
        title="Study Material Assistant API",
        version="0.1.0",
        description=(
            "RAG-powered study material assistant. Upload documents, generate summaries/topics, and chat grounded in retrieved context."
        ),
    )

    origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins or ["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"]
    )

    app.include_router(health_router)
    app.include_router(document_router, prefix="/api")
    app.include_router(chat_router, prefix="/api")

    return app


app = create_app()
