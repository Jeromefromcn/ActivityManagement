from dataclasses import dataclass

from sqlmodel import Field

from app.models.abstract_base_model import AbstractBaseModel


@dataclass
class EventSeatsModel(AbstractBaseModel, table = True):
    __tablename__ = "event_seats"

    event_id: int = Field(index = True, unique = True)
    remain_seats: int = Field(default = 0)
