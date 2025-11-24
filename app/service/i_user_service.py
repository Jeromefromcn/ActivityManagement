from abc import ABC, abstractmethod
from typing import Optional

from app.models.enums import UserTypeEnum
from app.models.user_model import UserModel


class IUserService(ABC):

    @abstractmethod
    def login(self, hkmu_id: str, user_type: UserTypeEnum) -> Optional[UserModel]:
        pass
