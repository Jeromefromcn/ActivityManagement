from typing import Optional

from sqlmodel import Session, select

from app.models.registration_model import RegistrationModel
from app.presistence.repositories.i_registration_repository import IRegistrationRepository


class RegistrationRepository(IRegistrationRepository):

    def __init__(self, session: Session):
        self.session = session

    def query_by_event_and_user(self, event_id: int, user_id: int) -> Optional[RegistrationModel]:
        statement = (select(RegistrationModel)
                     .where(RegistrationModel.event_id == event_id)
                     .where(RegistrationModel.student_user_id == user_id))
        return self.session.exec(statement).first()

    def create_registration(self, registration: RegistrationModel) -> Optional[RegistrationModel]:
        self.session.add(registration)
        self.session.commit()
        self.session.refresh(registration)
        return registration

    def update_registration(self, registration: RegistrationModel) -> Optional[RegistrationModel]:
        self.session.add(registration)
        self.session.commit()
        self.session.refresh(registration)
        return registration

    def query_by_user_id(self, user_id: int) -> Optional[list[RegistrationModel]]:
        statement = select(RegistrationModel).where(RegistrationModel.student_user_id == user_id)
        return self.session.exec(statement)
