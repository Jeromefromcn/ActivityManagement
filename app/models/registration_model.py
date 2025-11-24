from dataclasses import dataclass
from datetime import datetime
from typing import Optional

import sqlalchemy as sa
from sqlmodel import Field

from app.models.abstract_base_model import AbstractBaseModel
from app.models.enums import AttendanceStatusEnum
from app.presistence.int_enum import IntEnum


@dataclass
class RegistrationModel(AbstractBaseModel, table = True):
    __tablename__ = "registration"

    event_id: int = Field(index = True)
    student_user_id: int = Field(index = True)
    attendance_status: AttendanceStatusEnum = Field(sa_column = sa.Column(IntEnum(AttendanceStatusEnum), index = True))
    created_at: datetime = Field(default_factory = lambda: datetime.now())
    updated_at: Optional[datetime] = Field(
        default_factory = lambda: datetime.now(),
        sa_column_kwargs = {"onupdate": lambda: datetime.now()})
    # the HKMU id of the creator
    created_by: str = Field(max_length = 50)
    # the HKMU id of the updater
    updated_by: Optional[str] = Field(max_length = 50)
