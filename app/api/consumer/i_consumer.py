from abc import ABC, abstractmethod


class IConsumer(ABC):

    @abstractmethod
    def consume(self):
        pass
