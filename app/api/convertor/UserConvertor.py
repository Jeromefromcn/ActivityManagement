from typing import Optional

from app.api.schemas.user_schema import UserSchema
from app.models.enums import UserTypeEnum
from app.models.user_model import UserModel


def convert_user_model_to_schema(user: UserModel) -> Optional[UserSchema]:
    if user is None:
        return None
    return UserSchema(
        id = user.id,
        name = user.name,
        hkmu_id = user.hkmu_id,
        email = user.email,
        user_type = user.user_type.name,
        created_at = user.created_at,
        updated_at = user.updated_at,
        created_by = user.created_by,
        updated_by = user.updated_by,
    )


def convert_user_schema_to_model(user: UserSchema) -> Optional[UserModel]:
    if user is None:
        return None
    return UserModel(
        id = user.id,
        name = user.name,
        hkmu_id = user.hkmu_id,
        email = user.email,
        user_type = UserTypeEnum.__getitem__(user.user_type),
        created_at = user.created_at,
        updated_at = user.updated_at,
        created_by = user.created_by,
        updated_by = user.updated_by,
    )
