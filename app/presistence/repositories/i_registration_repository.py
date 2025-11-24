from abc import ABC, abstractmethod
from typing import Optional

from app.models.registration_model import RegistrationModel


class IRegistrationRepository(ABC):

    @abstractmethod
    def create_registration(self, registration: RegistrationModel) -> Optional[RegistrationModel]:
        pass

    @abstractmethod
    def query_by_event_and_user(self, event_id: int, user_id: int) -> Optional[RegistrationModel]:
        pass

    @abstractmethod
    def update_registration(self, registration: RegistrationModel) -> Optional[RegistrationModel]:
        pass

    @abstractmethod
    def query_by_user_id(self, user_id: int) -> Optional[list[RegistrationModel]]:
        pass
