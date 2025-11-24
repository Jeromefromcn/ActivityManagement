from abc import ABC, abstractmethod
from typing import Optional

from app.models.enums import UserTypeEnum
from app.models.user_model import UserModel


class IUserRepository(ABC):

    @abstractmethod
    def create_user(self, user: UserModel) -> Optional[UserModel]:
        pass

    @abstractmethod
    def query_user_by_hkmu_id_and_type(self, hkmu_id: str, user_type: UserTypeEnum) -> Optional[UserModel]:
        pass

    @abstractmethod
    def query_user_by_id(self, user_id) -> Optional[UserModel]:
        pass
