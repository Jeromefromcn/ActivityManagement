from datetime import datetime
from typing import Optional

from sqlmodel import Session, select

from app.models.event_model import EventModel
from app.presistence.repositories.i_event_repository import IEventRepository


class EventRepository(IEventRepository):

    def __init__(self, session: Session):
        self.session = session

    def create_event(self, event: EventModel) -> Optional[EventModel]:
        self.session.add(event)
        self.session.commit()
        self.session.refresh(event)
        return event

    def update_event(self, event: EventModel) -> Optional[EventModel]:
        existed = self.query_event_by_id(event.id)

        existed.title = event.title
        existed.event_type = event.event_type
        existed.description_url = event.description_url
        existed.event_start_time = event.event_start_time
        existed.event_end_time = event.event_end_time
        existed.location = event.location
        existed.facilitator_hkmu_id = event.facilitator_hkmu_id
        existed.available_seats = event.available_seats
        existed.registration_start_time = event.registration_start_time
        existed.updated_by = event.updated_by

        self.session.add(existed)
        self.session.commit()
        self.session.refresh(existed)
        return event

    def query_event_by_id(self, event_id: int) -> Optional[EventModel]:
        if event_id is None:
            return None
        statement = select(EventModel).where(EventModel.id == event_id)
        return self.session.exec(statement).first()

    def query_available_events(self) -> Optional[list[EventModel]]:
        current_time = datetime.now()
        statement = (select(EventModel)
                     .where(EventModel.registration_start_time < current_time)
                     .where(EventModel.event_start_time > current_time))
        return self.session.exec(statement)

    def query_event_by_creator(self, hkmu_id) -> Optional[list[EventModel]]:
        statement = select(EventModel).where(EventModel.created_by == hkmu_id)
        return self.session.exec(statement).all()
