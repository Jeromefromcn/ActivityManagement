from datetime import datetime
from typing import Optional

from app.api.schemas.abstract_base_schema import AbstractBaseSchema


class RegistrationSchema(AbstractBaseSchema):
    event_id: int
    student_user_id: int
    attendance_status: str
    created_at: datetime
    updated_at: Optional[datetime]
    created_by: str
    updated_by: Optional[str]
