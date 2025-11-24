from app.persistence.repositories.cart_repository import CartRepository
from app.persistence.repositories.user_repository import UserRepository
from app.serivce.user_service import UserService
from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.api.convertor.UserConvertor import user_model_to_user
from app.api.schemas.base_response import BaseResponse
from app.api.schemas.user_schema import UserSchema
from app.core.db_config import get_db_session

router = APIRouter()


def get_user_service(session: Session = Depends(get_db_session)) -> UserService:
    """Dependency that provides UserService instance"""
    user_repository = UserRepository(session)
    cart_repository = CartRepository(session)
    return UserService(user_repository, cart_repository)


@router.post("/auth/signup", response_model = BaseResponse[UserSchema])
def signup(user_name: str, service: UserService = Depends(get_user_service)) -> BaseResponse[UserSchema]:
    user_model = service.signup(user_name)
    user = user_model_to_user(user_model)
    return BaseResponse.create_success(data = user)


@router.post("/auth/login", response_model = BaseResponse[UserSchema])
def login(user_name: str, service: UserService = Depends(get_user_service)) -> BaseResponse[UserSchema]:
    user_model = service.login(user_name)
    user = user_model_to_user(user_model)
    return BaseResponse.create_success(data = user)
