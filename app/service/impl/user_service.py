from typing import Optional

from app.models.enums import UserTypeEnum
from app.models.user_model import UserModel
from app.presistence.repositories.i_user_repository import IUserRepository
from app.service.i_user_service import IUserService


class UserService(IUserService):

    def __init__(self, user_repository: IUserRepository):
        self.user_repository = user_repository

    def login(self, hkmu_id: str, user_type: UserTypeEnum) -> Optional[UserModel]:
        return self.user_repository.query_user_by_hkmu_id_and_type(hkmu_id, user_type)
