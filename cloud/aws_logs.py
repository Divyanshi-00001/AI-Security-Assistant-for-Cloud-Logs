import os
import boto3
from dotenv import load_dotenv

load_dotenv()


class AWSLogCollector:

    def __init__(self):

        self.client = boto3.client(
            "logs",
            aws_access_key_id=
            os.getenv(
                "AWS_ACCESS_KEY_ID"
            ),

            aws_secret_access_key=
            os.getenv(
                "AWS_SECRET_ACCESS_KEY"
            ),

            region_name=
            os.getenv(
                "AWS_REGION",
                "ap-south-1"
            )
        )

    def get_log_groups(
        self
    ):

        response = (
            self.client
            .describe_log_groups()
        )

        return [

            g[
                "logGroupName"
            ]

            for g in
            response[
                "logGroups"
            ]
        ]

    def fetch_logs(
        self,
        group,
        stream,
        limit=100
    ):

        response = (
            self.client
            .get_log_events(

                logGroupName=group,

                logStreamName=stream,

                limit=limit
            )
        )

        return response[
            "events"
        ]