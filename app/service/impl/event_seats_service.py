from app.models.event_seats_model import EventSeatsModel
from app.presistence.repositories.i_event_seats_repository import IEventSeatsRepository
from app.service.i_event_seats_service import IEventSeatsService


class EventSeatsService(IEventSeatsService):

    def __init__(self, event_seats_repository: IEventSeatsRepository):
        self.event_seats_repository = event_seats_repository

    def save(self, seats: EventSeatsModel):
        if seats is None or seats.event_id is None:
            return

        event_seats = self.event_seats_repository.query_by_event_id(seats.event_id)
        if event_seats is None:
            self.event_seats_repository.create_event_seats(seats)
        elif event_seats.remain_seats != seats.remain_seats:
            event_seats.remain_seats = seats.remain_seats
            self.event_seats_repository.update_event_seats(event_seats)
