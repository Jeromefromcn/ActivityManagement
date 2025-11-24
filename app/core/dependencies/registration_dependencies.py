from fastapi import Depends
from sqlmodel import Session

from app.core.db_config import get_db_session
from app.core.dependencies.event_dependencies import get_event_repository
from app.core.dependencies.event_seats_dependencies import get_event_seats_repository
from app.core.dependencies.user_dependencies import get_user_repository
from app.presistence.repositories.i_event_repository import IEventRepository
from app.presistence.repositories.i_event_seats_repository import IEventSeatsRepository
from app.presistence.repositories.i_registration_repository import IRegistrationRepository
from app.presistence.repositories.i_user_repository import IUserRepository
from app.presistence.repositories.impl.registration_repository import RegistrationRepository
from app.service.i_registration_service import IRegistrationService
from app.service.impl.registration_service import RegistrationService


def get_registration_repository(
        session: Session = Depends(get_db_session)) -> IRegistrationRepository:
    return RegistrationRepository(session)


def get_registration_service(
        registration_repository: IRegistrationRepository = Depends(get_registration_repository),
        event_repository: IEventRepository = Depends(get_event_repository),
        user_repository: IUserRepository = Depends(get_user_repository),
        event_seats_repository: IEventSeatsRepository = Depends(get_event_seats_repository)) -> IRegistrationService:
    return RegistrationService(registration_repository, event_repository,
                               user_repository, event_seats_repository)
