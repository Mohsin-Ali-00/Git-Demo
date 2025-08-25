from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api.routes import router as api_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="Two-Way Sign ↔ English & Sindhi Communication API",
        version="0.1.0",
        description=(
            "Real-time communication system: Sign Language ↔ English/Sindhi."
        ),
    )

    # Allow all origins during development
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(api_router, prefix="/api")

    return app


app = create_app()
