from datetime import datetime, timedelta

from loguru import logger
from sqlmodel import Session

from app.core.db_config import get_db_session_sync
from app.models.enums import UserTypeEnum, EventTypeEnum
from app.models.event_model import EventModel
from app.models.event_seats_model import EventSeatsModel
from app.models.user_model import UserModel
from app.presistence.repositories.impl.event_repository import EventRepository
from app.presistence.repositories.impl.event_seats_repository import EventSeatsRepository
from app.presistence.repositories.impl.user_repository import UserRepository

# initialize pre-configured data for testing purpose
def init_data():
    logger.info("Initializing data")
    session = get_db_session_sync()
    init_user(session)
    init_event(session)
    logger.info("Data initialized")


def init_event(session):
    event_repository = EventRepository(session)
    event_seats_repository = EventSeatsRepository(session)
    current_time = datetime.now()
    event1 = event_repository.create_event(
        EventModel(title = "Christmas Movie Day", event_type = EventTypeEnum.MOVIE_DAY,
                   description_url = "https://www.hkmu.edu.hk/el/language-centre/",
                   event_start_time = current_time + timedelta(days = 1),
                   event_end_time = current_time + timedelta(days = 1, hours = 1),
                   location = "The Language Centre, A0411, 4/F, Block A, Main Campus", facilitator_hkmu_id = "s1234567",
                   available_seats = 2, registration_start_time = current_time - timedelta(days = 1),
                   created_by = "s1234567"))
    event_seats_repository.create_event_seats(
        EventSeatsModel(event_id = event1.id, remain_seats = event1.available_seats))

    event2 = event_repository.create_event(
        EventModel(title = "Werewolves Board Game Day", event_type = EventTypeEnum.BOARD_GAME_DAY,
                   description_url = "https://www.hkmu.edu.hk/el/language-centre/",
                   event_start_time = current_time + timedelta(days = 2),
                   event_end_time = current_time + timedelta(days = 2, hours = 1),
                   location = "The Language Centre, A0411, 4/F, Block A, Main Campus", facilitator_hkmu_id = "s7654321",
                   available_seats = 3, registration_start_time = current_time + timedelta(days = 1),
                   created_by = "s1234567"))
    event_seats_repository.create_event_seats(
        EventSeatsModel(event_id = event2.id, remain_seats = event2.available_seats))

    event3 = event_repository.create_event(
        EventModel(title = "Opening Reading", event_type = EventTypeEnum.BOOK_CLUB,
                   description_url = "https://www.hkmu.edu.hk/el/language-centre/",
                   event_start_time = current_time - timedelta(days = 2),
                   event_end_time = current_time - timedelta(days = 2, hours = 1),
                   location = "The Language Centre, A0411, 4/F, Block A, Main Campus",
                   facilitator_hkmu_id = "s1234567", available_seats = 3,
                   registration_start_time = current_time - timedelta(days = 3),
                   created_by = "s1234567"))
    event_seats_repository.create_event_seats(
        EventSeatsModel(event_id = event3.id, remain_seats = event3.available_seats))

    event4 = event_repository.create_event(
        EventModel(title = "Culture Workshop", event_type = EventTypeEnum.WORKSHOP,
                   description_url = "https://www.hkmu.edu.hk/el/language-centre/",
                   event_start_time = current_time + timedelta(days = 2),
                   event_end_time = current_time + timedelta(days = 2, hours = 1),
                   location = "The Language Centre, A0411, 4/F, Block A, Main Campus",
                   facilitator_hkmu_id = "s7654321", available_seats = 3,
                   registration_start_time = current_time - timedelta(days = 1),
                   created_by = "s1234567"))
    event_seats_repository.create_event_seats(
        EventSeatsModel(event_id = event4.id, remain_seats = event4.available_seats))

    event5 = event_repository.create_event(
        EventModel(title = "Face to Face English Corner", event_type = EventTypeEnum.ENGLISH_CORNER,
                   description_url = "https://www.hkmu.edu.hk/el/language-centre/",
                   event_start_time = current_time + timedelta(days = 3),
                   event_end_time = current_time + timedelta(days = 3, hours = 1),
                   location = "The Language Centre, A0411, 4/F, Block A, Main Campus", facilitator_hkmu_id = "s7654321",
                   available_seats = 5, registration_start_time = current_time - timedelta(days = 2),
                   created_by = "s7654321"))
    event_seats_repository.create_event_seats(
        EventSeatsModel(event_id = event5.id, remain_seats = event5.available_seats))


def init_user(session: Session):
    user_repository = UserRepository(session)
    user_repository.create_user(
        UserModel(hkmu_id = "s1391213", name = "JIANG, Long", email = "s1391213@hkmu.edu.hk",
                  user_type = UserTypeEnum.STUDENT, created_by = UserTypeEnum.SYSTEM.name))
    user_repository.create_user(
        UserModel(hkmu_id = "s1391214", name = "ZHANG, Three", email = "s1391214@hkmu.edu.hk",
                  user_type = UserTypeEnum.STUDENT, created_by = UserTypeEnum.SYSTEM.name))
    user_repository.create_user(
        UserModel(hkmu_id = "s1391215", name = "LEE, Four", email = "s1391215@hkmu.edu.hk",
                  user_type = UserTypeEnum.STUDENT, created_by = UserTypeEnum.SYSTEM.name))
    user_repository.create_user(
        UserModel(hkmu_id = "s1391216", name = "Wang, Five", email = "s1391216@hkmu.edu.hk",
                  user_type = UserTypeEnum.STUDENT, created_by = UserTypeEnum.SYSTEM.name))
    user_repository.create_user(
        UserModel(hkmu_id = "s1234567", name = "Jessica LAM Ken Tung", email = "jktlam@hkmu.edu.hk",
                  user_type = UserTypeEnum.FACILITATOR, created_by = UserTypeEnum.SYSTEM.name))
    user_repository.create_user(
        UserModel(hkmu_id = "s7654321", name = "Jenny WONG Cheuk Yan", email = "cywong@hkmu.edu.hk",
                  user_type = UserTypeEnum.FACILITATOR, created_by = UserTypeEnum.SYSTEM.name))
