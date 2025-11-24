from datetime import datetime
from typing import Optional

from app.api.schemas.abstract_base_schema import AbstractBaseSchema


class UserSchema(AbstractBaseSchema):
    hkmu_id: str
    name: str
    email: str
    user_type: str
    created_at: datetime
    updated_at: Optional[datetime]
    created_by: str
    updated_by: Optional[str]
