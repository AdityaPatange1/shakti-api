from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import get_settings
from app.db.mongo import MongoManager
from app.db.repositories import (
    InMemoryEventRepository,
    InMemoryUserRepository,
    MongoEventRepository,
    MongoUserRepository,
)
from app.routers.admin import router as admin_router
from app.routers.health import router as health_router
from app.routers.shakti import router as shakti_router
from app.services.ollama_client import InMemoryOllamaClient, OllamaClient
from app.services.shakti_service import ShaktiService


def create_app(testing: bool = False) -> FastAPI:
    settings = get_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        app.state.settings = settings
        if testing:
            user_repository = InMemoryUserRepository()
            event_repository = InMemoryEventRepository()
            ollama_client = InMemoryOllamaClient()
        else:
            mongo_manager = MongoManager(settings)
            await mongo_manager.connect()
            app.state.mongo_manager = mongo_manager

            user_repository = MongoUserRepository(mongo_manager.db)
            event_repository = MongoEventRepository(mongo_manager.db)
            await user_repository.ensure_indexes()
            await event_repository.ensure_indexes()
            ollama_client = OllamaClient(settings)

        app.state.user_repository = user_repository
        app.state.event_repository = event_repository
        app.state.shakti_service = ShaktiService(event_repository=event_repository, ollama_client=ollama_client)

        yield

        if not testing and hasattr(app.state, "mongo_manager"):
            await app.state.mongo_manager.disconnect()

    app = FastAPI(title=settings.app_name, lifespan=lifespan)
    app.include_router(health_router)
    app.include_router(admin_router)
    app.include_router(shakti_router)
    return app


app = create_app()
