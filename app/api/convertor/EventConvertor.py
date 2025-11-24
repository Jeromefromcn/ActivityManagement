from typing import Optional

from app.api.schemas.event_schema import EventSchema
from app.models.enums import EventTypeEnum
from app.models.event_model import EventModel


def convert_event_model_to_schema(event: EventModel) -> Optional[EventSchema]:
    if event is None:
        return None
    return EventSchema(
        id = event.id,
        title = event.title,
        event_type = event.event_type.name,
        description_url = event.description_url,
        event_start_time = event.event_start_time,
        event_end_time = event.event_end_time,
        location = event.location,
        facilitator_hkmu_id = event.facilitator_hkmu_id,
        available_seats = event.available_seats,
        registration_start_time = event.registration_start_time,
        created_at = event.created_at,
        updated_at = event.updated_at,
        created_by = event.created_by,
        updated_by = event.updated_by,
    )


def convert_event_schema_to_model(event: EventSchema) -> Optional[EventModel]:
    if event is None:
        return None
    return EventModel(
        id = event.id,
        title = event.title,
        event_type = EventTypeEnum.__getitem__(event.event_type),
        description_url = event.description_url,
        event_start_time = event.event_start_time,
        event_end_time = event.event_end_time,
        location = event.location,
        facilitator_hkmu_id = event.facilitator_hkmu_id,
        available_seats = event.available_seats,
        registration_start_time = event.registration_start_time,
        created_at = event.created_at,
        updated_at = event.updated_at,
        created_by = event.created_by,
        updated_by = event.updated_by,
    )


def convert_event_model_to_schema_list(event_list: list[EventModel]) -> Optional[list[EventSchema]]:
    if event_list is None:
        return None
    return [convert_event_model_to_schema(event) for event in event_list]
