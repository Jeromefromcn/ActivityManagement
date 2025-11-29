from fastapi import APIRouter, Depends

from app.api.convertor.UserConvertor import convert_user_model_to_schema
from app.api.schemas.base_response import BaseResponse
from app.api.schemas.user_schema import UserSchema
from app.core.dependencies.user_dependencies import get_user_service
from app.models.enums import UserTypeEnum
from app.service.i_user_service import IUserService

router = APIRouter(prefix = "/auth")

# user login function to identify the user type for further operations
@router.post("/login", response_model = BaseResponse[UserSchema])
def login(hkmu_id: str, user_type: str, service: IUserService = Depends(get_user_service)) -> BaseResponse[UserSchema]:
    user_model = service.login(hkmu_id, UserTypeEnum.__getitem__(user_type))
    user_schema = convert_user_model_to_schema(user_model)
    return BaseResponse.create_success(data = user_schema)
