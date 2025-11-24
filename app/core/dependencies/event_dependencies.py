from fastapi import Depends
from redislite.client import Redis
from sqlmodel import Session

from app.core.db_config import get_db_session
from app.core.redis_config import get_redis_connection
from app.presistence.repositories.i_event_repository import IEventRepository
from app.presistence.repositories.i_message_repository import IMessageRepository
from app.presistence.repositories.impl.event_repository import EventRepository
from app.presistence.repositories.impl.message_repository import MessageRepository
from app.service.i_event_service import IEventService
from app.service.impl.event_service import EventService


def get_event_repository(
        session: Session = Depends(get_db_session)) -> IEventRepository:
    return EventRepository(session)


def get_message_repository(
        connection: Redis = Depends(get_redis_connection)) -> IMessageRepository:
    return MessageRepository(connection)


def get_event_service(
        event_repository: IEventRepository = Depends(get_event_repository),
        message_repository: IMessageRepository = Depends(get_message_repository)) -> IEventService:
    return EventService(event_repository, message_repository)
