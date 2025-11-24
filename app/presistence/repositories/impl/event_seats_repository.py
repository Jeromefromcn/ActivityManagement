from typing import Optional

from sqlmodel import Session, select

from app.models.event_seats_model import EventSeatsModel
from app.presistence.repositories.i_event_seats_repository import IEventSeatsRepository


class EventSeatsRepository(IEventSeatsRepository):

    def __init__(self, session: Session):
        self.session = session

    def create_event_seats(self, event_seats: EventSeatsModel) -> Optional[EventSeatsModel]:
        self.session.add(event_seats)
        self.session.commit()
        self.session.refresh(event_seats)
        return event_seats

    def update_event_seats(self, event_seats: EventSeatsModel) -> Optional[EventSeatsModel]:
        self.session.add(event_seats)
        self.session.commit()
        self.session.refresh(event_seats)
        return event_seats

    def query_by_event_id(self, event_id: int) -> Optional[EventSeatsModel]:
        if event_id is None:
            return None
        statement = select(EventSeatsModel).where(EventSeatsModel.event_id == event_id)
        return self.session.exec(statement).first()
