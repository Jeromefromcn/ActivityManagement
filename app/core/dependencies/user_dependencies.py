from fastapi import Depends
from sqlmodel import Session

from app.core.db_config import get_db_session
from app.presistence.repositories.i_user_repository import IUserRepository
from app.presistence.repositories.impl.user_repository import UserRepository
from app.service.i_user_service import IUserService
from app.service.impl.user_service import UserService


def get_user_repository(
        session: Session = Depends(get_db_session)) -> IUserRepository:
    return UserRepository(session)


def get_user_service(
        user_repository: IUserRepository = Depends(get_user_repository)) -> IUserService:
    return UserService(user_repository)
