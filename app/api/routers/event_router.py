from fastapi import APIRouter, Depends

from app.api.convertor.EventConvertor import convert_event_schema_to_model, convert_event_model_to_schema, \
    convert_event_model_to_schema_list
from app.api.schemas.base_response import BaseResponse
from app.api.schemas.event_schema import EventSchema
from app.core.dependencies.event_dependencies import get_event_service
from app.service.i_event_service import IEventService

router = APIRouter(prefix = "/event")

# to create or update event
@router.post("/save", response_model = BaseResponse[EventSchema])
def save(event: EventSchema, service: IEventService = Depends(get_event_service)) -> BaseResponse[EventSchema]:
    event_model = service.save(convert_event_schema_to_model(event))
    event_schema = convert_event_model_to_schema(event_model)
    return BaseResponse.create_success(data = event_schema)


@router.get("/get_by_id", response_model = BaseResponse[EventSchema])
def get_by_id(event_id: int, service: IEventService = Depends(get_event_service)) -> BaseResponse[EventSchema]:
    event_model = service.query_by_id(event_id)
    event_schema = convert_event_model_to_schema(event_model)
    return BaseResponse.create_success(data = event_schema)

# query all events that started to register and not yet conducted
@router.get("/get_available_event", response_model = BaseResponse[list[EventSchema]])
def get_available_event(service: IEventService = Depends(get_event_service)) -> BaseResponse[list[EventSchema]]:
    event_list = service.query_available_events()
    return BaseResponse.create_success(data = convert_event_model_to_schema_list(event_list))

# query all the event that someone created by passing the creator's MUID
@router.get("/get_my_event", response_model = BaseResponse[list[EventSchema]])
def get_my_event(hkmu_id: str, service: IEventService = Depends(get_event_service)) -> BaseResponse[list[EventSchema]]:
    event_list = service.query_event_by_creator(hkmu_id)
    return BaseResponse.create_success(data = convert_event_model_to_schema_list(event_list))
