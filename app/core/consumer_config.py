from app.api.consumer.event_modificaiton_consumer import EventModificationConsumer


# start all the consumers
def init_consumer():
    consumers = [EventModificationConsumer()]
    for consumer in consumers:
        consumer.consume()
