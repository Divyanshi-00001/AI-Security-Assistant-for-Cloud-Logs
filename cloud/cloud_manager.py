import re
import pandas as pd


class CloudParser:

    def parse(
        self,
        logs
    ):

        rows = []

        for log in logs:

            message = log.get(
                "message",
                ""
            )

            ip_match = re.search(
                r'(\d+\.\d+\.\d+\.\d+)',
                message
            )

            ip = (
                ip_match.group(1)
                if ip_match
                else "unknown"
            )

            event = (
                "login_failed"
                if "failed"
                in message.lower()
                else "other"
            )

            rows.append({

                "timestamp":
                    pd.to_datetime(
                        log[
                            "timestamp"
                        ],
                        unit="ms"
                    ),

                "user":
                    "unknown",

                "ip":
                    ip,

                "event":
                    event,

                "service":
                    "cloud"
            })

        return pd.DataFrame(
            rows
        )