from abc import ABC, abstractmethod
from typing import Optional

from app.models.registration_model import RegistrationModel


class IRegistrationService(ABC):

    @abstractmethod
    def register(self, event_id: int, user_id: int) -> Optional[RegistrationModel]:
        pass

    @abstractmethod
    def check_in(self, event_id: int, user_id: int) -> Optional[RegistrationModel]:
        pass

    @abstractmethod
    def query_registration_by_user(self, user_id: int) -> Optional[list[RegistrationModel]]:
        pass
