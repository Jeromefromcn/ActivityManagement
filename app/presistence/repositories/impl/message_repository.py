import json

from loguru import logger
from redislite.client import Redis

from app.presistence.repositories.i_message_repository import IMessageRepository
from app.utils.topic_constant import EVENT_MODIFICATION


class MessageRepository(IMessageRepository):

    def __init__(self, connection: Redis):
        self.connection = connection

    def send_event_modification_message(self, message: dict):
        json_message = json.dumps(message)
        logger.debug(f"Sending event modification message: {json_message}")
        self.connection.publish(EVENT_MODIFICATION, json_message)
