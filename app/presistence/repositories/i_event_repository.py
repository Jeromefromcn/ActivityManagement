from abc import ABC, abstractmethod
from typing import Optional

from app.models.event_model import EventModel


class IEventRepository(ABC):

    @abstractmethod
    def create_event(self, event: EventModel) -> Optional[EventModel]:
        pass

    @abstractmethod
    def update_event(self, event: EventModel) -> Optional[EventModel]:
        pass

    @abstractmethod
    def query_event_by_id(self, event_id: int) -> Optional[EventModel]:
        pass

    @abstractmethod
    def query_available_events(self) -> Optional[list[EventModel]]:
        pass

    @abstractmethod
    def query_event_by_creator(self, hkmu_id) -> Optional[list[EventModel]]:
        pass
