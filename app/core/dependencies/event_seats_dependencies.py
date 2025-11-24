from app.core.db_config import get_db_session_sync
from app.presistence.repositories.i_event_seats_repository import IEventSeatsRepository
from app.presistence.repositories.impl.event_seats_repository import EventSeatsRepository
from app.service.i_event_seats_service import IEventSeatsService
from app.service.impl.event_seats_service import EventSeatsService


def get_event_seats_repository() -> IEventSeatsRepository:
    return EventSeatsRepository(get_db_session_sync())


def get_event_seats_service() -> IEventSeatsService:
    return EventSeatsService(get_event_seats_repository())
