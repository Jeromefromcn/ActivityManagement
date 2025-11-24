from datetime import datetime
from typing import Optional

from fastapi import HTTPException
from starlette import status

from app.models.event_model import EventModel
from app.presistence.repositories.i_event_repository import IEventRepository
from app.presistence.repositories.i_message_repository import IMessageRepository
from app.service.i_event_service import IEventService


class EventService(IEventService):

    def __init__(self, event_repository: IEventRepository, message_repository: IMessageRepository):
        self.event_repository = event_repository
        self.message_repository = message_repository

    def save(self, event: EventModel) -> Optional[EventModel]:
        if event is None:
            return None
        if event.id is None:
            modified_event = self.__create_event(event)
        else:
            modified_event = self.__update_event(event)

        # send a message to initial or update the EventSeats
        self.__send_event_modified_message(modified_event)
        return modified_event

    def query_by_id(self, event_id) -> Optional[EventModel]:
        return self.event_repository.query_event_by_id(event_id)

    def query_available_events(self) -> Optional[list[EventModel]]:
        return self.event_repository.query_available_events()

    def query_event_by_creator(self, hkmu_id) -> Optional[list[EventModel]]:
        return self.event_repository.query_event_by_creator(hkmu_id)

    def __create_event(self, event: EventModel):
        return self.event_repository.create_event(event)

    def __update_event(self, event: EventModel):
        if (event.registration_start_time is None
                or event.registration_start_time < datetime.now()):
            raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST,
                                detail = "Can not be modified after registration start time")
        return self.event_repository.update_event(event)

    def __send_event_modified_message(self, modified_event: EventModel):
        self.message_repository.send_event_modification_message(
            {"id": modified_event.id, "available_seats": modified_event.available_seats})
