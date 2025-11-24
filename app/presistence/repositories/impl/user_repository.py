from typing import Optional

from sqlmodel import Session, select

from app.models.enums import UserTypeEnum
from app.models.user_model import UserModel
from app.presistence.repositories.i_user_repository import IUserRepository


class UserRepository(IUserRepository):

    def __init__(self, session: Session):
        self.session = session

    def create_user(self, user: UserModel) -> Optional[UserModel]:
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user

    def query_user_by_hkmu_id_and_type(self, hkmu_id: str, user_type: UserTypeEnum) -> Optional[UserModel]:
        if hkmu_id is None or user_type is None:
            return None
        statement = (select(UserModel)
                     .where(UserModel.hkmu_id == hkmu_id)
                     .where(UserModel.user_type == user_type.value))
        return self.session.exec(statement).first()

    def query_user_by_id(self, user_id) -> Optional[UserModel]:
        statement = select(UserModel).where(UserModel.id == user_id)
        return self.session.exec(statement).first()
