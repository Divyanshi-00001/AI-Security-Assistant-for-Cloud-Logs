import json

from kafka import (
    KafkaConsumer
)


class LogConsumer:

    def __init__(
        self,
        topic,
        server=
        "localhost:9092"
    ):

        self.consumer = (
            KafkaConsumer(

                topic,

                bootstrap_servers=
                server,

                auto_offset_reset=
                "earliest",

                value_deserializer=
                lambda x:
                json.loads(
                    x.decode(
                        "utf-8"
                    )
                )
            )
        )

    def consume(
        self
    ):

        for message in (
            self.consumer
        ):

            yield (
                message.value
            )