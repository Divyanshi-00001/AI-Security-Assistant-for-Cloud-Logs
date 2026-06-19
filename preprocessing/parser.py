import pandas as pd


class LogParser:

    REQUIRED_COLUMNS = [
        "timestamp",
        "user",
        "ip",
        "event",
        "service"
    ]

    def validate(
        self,
        df
    ):

        missing = [
            col
            for col in self.REQUIRED_COLUMNS
            if col not in df.columns
        ]

        if missing:
            raise ValueError(
                f"Missing columns: {missing}"
            )

        df = df.dropna(
            subset=self.REQUIRED_COLUMNS
        )

        return df

    def parse_timestamp(
        self,
        df
    ):

        df["timestamp"] = pd.to_datetime(
            df["timestamp"],
            errors="coerce"
        )

        df = df.dropna(
            subset=["timestamp"]
        )

        return df

    def extract_time_features(
        self,
        df
    ):

        df["hour"] = (
            df["timestamp"]
            .dt.hour
        )

        df["weekday"] = (
            df["timestamp"]
            .dt.day_name()
        )

        df["day"] = (
            df["timestamp"]
            .dt.day
        )

        return df

    def classify_event(
        self,
        df
    ):

        def classify(event):

            event = event.lower()

            if "failed" in event:
                return (
                    "authentication_failure"
                )

            elif "success" in event:
                return (
                    "authentication_success"
                )

            return "other"

        df["event_category"] = (
            df["event"]
            .apply(classify)
        )

        return df

    def add_features(
        self,
        df
    ):

        df["failed_flag"] = (
            df["event"]
            == "login_failed"
        ).astype(int)

        df["external_ip"] = (
            ~df["ip"]
            .str.startswith(
                (
                    "192.168",
                    "10.",
                    "172."
                )
            )
        ).astype(int)

        return df

    def preprocess(
        self,
        df
    ):

        df = self.validate(df)

        df = self.parse_timestamp(df)

        df = self.extract_time_features(df)

        df = self.classify_event(df)

        df = self.add_features(df)

        return df