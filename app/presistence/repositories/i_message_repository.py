from abc import ABC, abstractmethod


class IMessageRepository(ABC):

    @abstractmethod
    def send_event_modification_message(self, message: dict):
        pass
