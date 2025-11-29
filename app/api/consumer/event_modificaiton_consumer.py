import json

from loguru import logger

from app.api.consumer.i_consumer import IConsumer
from app.core.dependencies.event_seats_dependencies import get_event_seats_service
from app.core.redis_config import get_redis_connection_sync
from app.models.event_seats_model import EventSeatsModel
from app.utils.topic_constant import EVENT_MODIFICATION


class EventModificationConsumer(IConsumer):

    # consume the event modification message for creating the EventSeats for Event modified.
    def consume(self):
        logger.info(f"{self.__class__.__name__} has started to consume topic {EVENT_MODIFICATION}")
        connection = get_redis_connection_sync()

        pubsub = connection.pubsub()
        pubsub.subscribe(**{EVENT_MODIFICATION: self.__handle_message})
        pubsub.run_in_thread(sleep_time = 0.001)

    def __handle_message(self, message):
        if message['type'] == 'message':
            received_data = json.loads(message['data'])
            logger.debug(received_data)
            service = get_event_seats_service()
            service.save(EventSeatsModel(event_id = received_data['id'],
                                         remain_seats = received_data['available_seats']))
