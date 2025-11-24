from fastapi import FastAPI
from loguru import logger
from starlette.staticfiles import StaticFiles

from app.api.api_router import api_router
from app.core.lifespan import lifespan


def init_fastapi() -> FastAPI:
    logger.info(f"Initializing FastAPI app")
    app = FastAPI(
        title = "LanguageCenterActivityManagement",
        description = "LanguageCenterActivityManagement",
        lifespan = lifespan,
    )

    app.include_router(api_router)

    app.mount("/static", StaticFiles(directory = "static"), name = "static")
    logger.info(f"FastAPI app initialized")
    return app
