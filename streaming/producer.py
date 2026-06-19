import json

from kafka import (
    KafkaProducer
)


class LogProducer:

    def __init__(
        self,
        server=
        "localhost:9092"
    ):

        self.producer = (
            KafkaProducer(

                bootstrap_servers=
                server,

                value_serializer=
                lambda v:
                json.dumps(v)
                .encode(
                    "utf-8"
                )
            )
        )

    def send(
        self,
        topic,
        message
    ):

        self.producer.send(
            topic,
            message
        )

        self.producer.flush()