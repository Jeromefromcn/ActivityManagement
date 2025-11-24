from abc import ABC, abstractmethod
from typing import Optional

from app.models.event_seats_model import EventSeatsModel


class IEventSeatsRepository(ABC):

    @abstractmethod
    def create_event_seats(self, event_seats: EventSeatsModel) -> Optional[EventSeatsModel]:
        pass

    @abstractmethod
    def update_event_seats(self, event_seats: EventSeatsModel) -> Optional[EventSeatsModel]:
        pass

    @abstractmethod
    def query_by_event_id(self, event_id: int) -> Optional[EventSeatsModel]:
        pass
