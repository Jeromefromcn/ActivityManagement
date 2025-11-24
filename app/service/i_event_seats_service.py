from abc import ABC, abstractmethod

from app.models.event_seats_model import EventSeatsModel


class IEventSeatsService(ABC):

    @abstractmethod
    def save(self, seats: EventSeatsModel):
        pass
