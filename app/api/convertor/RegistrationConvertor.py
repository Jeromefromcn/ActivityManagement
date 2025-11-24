from typing import Optional

from app.api.schemas.registration_schema import RegistrationSchema
from app.models.enums import AttendanceStatusEnum
from app.models.registration_model import RegistrationModel


def convert_registration_model_to_schema(registration: RegistrationModel) -> Optional[RegistrationSchema]:
    if registration is None:
        return None
    return RegistrationSchema(
        id = registration.id,
        event_id = registration.event_id,
        student_user_id = registration.student_user_id,
        attendance_status = registration.attendance_status.name,
        created_at = registration.created_at,
        updated_at = registration.updated_at,
        created_by = registration.created_by,
        updated_by = registration.updated_by,
    )


def convert_registration_schema_to_model(registration: RegistrationSchema) -> Optional[RegistrationModel]:
    if registration is None:
        return None
    return RegistrationModel(
        id = registration.id,
        event_id = registration.event_id,
        student_user_id = registration.student_user_id,
        attendance_status = AttendanceStatusEnum.__getitem__(registration.attendance_status),
        created_at = registration.created_at,
        updated_at = registration.updated_at,
        created_by = registration.created_by,
        updated_by = registration.updated_by,
    )


def convert_registration_model_to_schema_list(registration_list: list[RegistrationModel]) \
        -> Optional[list[RegistrationSchema]]:
    if registration_list is None:
        return None
    return [convert_registration_model_to_schema(registration) for registration in registration_list]
