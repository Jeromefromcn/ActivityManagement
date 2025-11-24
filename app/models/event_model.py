from dataclasses import dataclass
from datetime import datetime
from typing import Optional

import sqlalchemy as sa
from sqlmodel import Field

from app.models.abstract_base_model import AbstractBaseModel
from app.models.enums import EventTypeEnum
from app.presistence.int_enum import IntEnum


@dataclass
class EventModel(AbstractBaseModel, table = True):
    __tablename__ = "event"

    title: str = Field(max_length = 100)
    event_type: EventTypeEnum = Field(sa_column = sa.Column(IntEnum(EventTypeEnum), index = True))
    description_url: str = Field(max_length = 512)
    event_start_time: datetime = Field()
    event_end_time: datetime = Field()
    location: str = Field(max_length = 100)
    facilitator_hkmu_id: str = Field(index = True, max_length = 50)
    available_seats: int = Field(default = 0)
    registration_start_time: datetime = Field()
    created_at: datetime = Field(default_factory = lambda: datetime.now())
    updated_at: Optional[datetime] = Field(
        default_factory = lambda: datetime.now(),
        sa_column_kwargs = {"onupdate": lambda: datetime.now()})
    # the HKMU id of the creator
    created_by: str = Field(max_length = 50)
    # the HKMU id of the updater
    updated_by: Optional[str] = Field(max_length = 50)
