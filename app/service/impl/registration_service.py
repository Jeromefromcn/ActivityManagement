from datetime import datetime
from typing import Optional

from fastapi import HTTPException
from starlette import status

from app.models.enums import AttendanceStatusEnum
from app.models.event_model import EventModel
from app.models.event_seats_model import EventSeatsModel
from app.models.registration_model import RegistrationModel
from app.presistence.repositories.i_event_repository import IEventRepository
from app.presistence.repositories.i_event_seats_repository import IEventSeatsRepository
from app.presistence.repositories.i_registration_repository import IRegistrationRepository
from app.presistence.repositories.i_user_repository import IUserRepository
from app.service.i_registration_service import IRegistrationService


# the most complicated logic of this project. depending on all the repositories
class RegistrationService(IRegistrationService):

    def __init__(self, registration_repository: IRegistrationRepository,
                 event_repository: IEventRepository,
                 user_repository: IUserRepository,
                 event_seats_repository: IEventSeatsRepository):
        self.registration_repository = registration_repository
        self.event_repository = event_repository
        self.user_repository = user_repository
        self.event_seats_repository = event_seats_repository

    def register(self, event_id: int, user_id: int) -> Optional[RegistrationModel]:
        if event_id is None or user_id is None:
            raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST,
                                detail = "You must provide both an event id and a user id")
        # query event
        event = self.event_repository.query_event_by_id(event_id)
        # query event seats
        event_seats = self.event_seats_repository.query_by_event_id(event_id)
        # check event and evet seats existence
        if event is None or event_seats is None:
            raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                                detail = "No event existed")
        user = self.user_repository.query_user_by_id(user_id)
        if user is None:
            raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                                detail = "No user existed")
        # business logic checking. only can register events that started registration, not yet conducted
        # and still have remained seats
        self.__check_registration_rule(event, event_seats)

        event_seats.remain_seats -= 1

        # update the newly remained seats
        self.event_seats_repository.update_event_seats(event_seats)

        # create registration
        return self.registration_repository.create_registration(RegistrationModel(
            event_id = event_id, student_user_id = user_id, attendance_status = AttendanceStatusEnum.PENDING,
            created_by = user.hkmu_id, updated_by = user.hkmu_id))

    # change the status of registration to attended
    def check_in(self, event_id: int, user_id: int) -> Optional[RegistrationModel]:
        if event_id is None or user_id is None:
            raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST,
                                detail = "You must provide both an event id and a user id")
        registration = self.registration_repository.query_by_event_and_user(event_id, user_id)
        if registration is None:
            raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                                detail = "No registration existed")
        registration.attendance_status = AttendanceStatusEnum.ATTENDED
        return self.registration_repository.update_registration(registration)

    def query_registration_by_user(self, user_id: int) -> Optional[list[RegistrationModel]]:
        return self.registration_repository.query_by_user_id(user_id)

    def __check_registration_rule(self, event: EventModel, event_seats: EventSeatsModel):
        current_time = datetime.now()
        if event.registration_start_time > current_time:
            raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST,
                                detail = "Not yet started registration")
        if event.event_start_time < current_time:
            raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST,
                                detail = "Event already started")
        if event_seats.remain_seats <= 0:
            raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST,
                                detail = "Not enough seats")
