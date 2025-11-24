from datetime import datetime
from typing import Optional

from app.api.schemas.abstract_base_schema import AbstractBaseSchema


class EventSchema(AbstractBaseSchema):
    title: str
    event_type: str
    description_url: str
    event_start_time: datetime
    event_end_time: datetime
    location: str
    facilitator_hkmu_id: str
    available_seats: int
    registration_start_time: datetime
    created_at: datetime
    updated_at: Optional[datetime]
    created_by: str
    updated_by: Optional[str]
