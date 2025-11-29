from fastapi import APIRouter, Depends

from app.api.convertor.RegistrationConvertor import convert_registration_model_to_schema, \
    convert_registration_model_to_schema_list
from app.api.schemas.base_response import BaseResponse
from app.api.schemas.registration_schema import RegistrationSchema
from app.core.dependencies.registration_dependencies import get_registration_service
from app.service.i_registration_service import IRegistrationService

router = APIRouter(prefix = "/registration")


# for students to register an event
@router.post("/register", response_model = BaseResponse[RegistrationSchema])
def register(event_id: int, user_id: int, service: IRegistrationService = Depends(get_registration_service)) \
        -> BaseResponse[RegistrationSchema]:
    registration_model = service.register(event_id, user_id)
    registration_schema = None
    if registration_model:
        registration_schema = convert_registration_model_to_schema(registration_model)
    return BaseResponse.create_success(data = registration_schema)

# for students to check in an event
@router.post("/check_in", response_model = BaseResponse[RegistrationSchema])
def check_in(event_id: int, user_id: int, service: IRegistrationService = Depends(get_registration_service)) \
        -> BaseResponse[RegistrationSchema]:
    registration_model = service.check_in(event_id, user_id)
    registration_schema = None
    if registration_model:
        registration_schema = convert_registration_model_to_schema(registration_model)
    return BaseResponse.create_success(data = registration_schema)

# for students to review all they registered events
@router.get("/get_my_registration", response_model = BaseResponse[list[RegistrationSchema]])
def get_my_registration(user_id: int, service: IRegistrationService = Depends(get_registration_service)) \
        -> BaseResponse[list[RegistrationSchema]]:
    registration_list = service.query_registration_by_user(user_id)
    return BaseResponse.create_success(data = convert_registration_model_to_schema_list(registration_list))
