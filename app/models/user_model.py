from dataclasses import dataclass
from datetime import datetime
from typing import Optional

import sqlalchemy as sa
from sqlmodel import Field

from app.models.abstract_base_model import AbstractBaseModel
from app.models.enums import UserTypeEnum
from app.presistence.int_enum import IntEnum


@dataclass
class UserModel(AbstractBaseModel, table = True):
    __tablename__ = "user"

    # staff ids or student ids of the users
    hkmu_id: str = Field(index = True, max_length = 50)
    name: str = Field(max_length = 100)
    email: str = Field(max_length = 100)
    user_type: UserTypeEnum = Field(sa_column = sa.Column(IntEnum(UserTypeEnum), index = True))
    created_at: datetime = Field(default_factory = lambda: datetime.now())
    updated_at: Optional[datetime] = Field(
        default_factory = lambda: datetime.now(),
        sa_column_kwargs = {"onupdate": lambda: datetime.now()})
    # the HKMU id of the creator
    created_by: str = Field(max_length = 50)
    # the HKMU id of the updater
    updated_by: Optional[str] = Field(max_length = 50)
