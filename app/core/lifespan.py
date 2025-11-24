from contextlib import asynccontextmanager

from fastapi import FastAPI
from loguru import logger

from app.core.consumer_config import init_consumer
from app.core.db_config import create_tables
from app.core.redis_config import reset_redis
from app.utils.db_data_init import init_data


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting lifespan...")
    # create all the tables managed by SQLModel
    create_tables()

    # initialize preset data
    init_data()

    # empty redis db
    reset_redis()

    # initialize message consumers
    init_consumer()

    logger.info("lifespan finished")

    yield
    logger.info("Application shutting down...")
