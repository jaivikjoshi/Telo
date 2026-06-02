from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import models  # noqa: F401
from app.config import get_settings
from app.database import Base, engine
from app.routers import businesses, conversations, dashboard, health, knowledge_base, twilio


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(health.router)
    app.include_router(twilio.router)
    app.include_router(conversations.router)
    app.include_router(knowledge_base.router)
    app.include_router(businesses.router)
    app.include_router(dashboard.router)
    return app


app = create_app()


@app.on_event("startup")
def create_local_tables() -> None:
    Base.metadata.create_all(bind=engine)
