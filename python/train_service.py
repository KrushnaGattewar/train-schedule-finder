import os

import requests


class TrainServiceConfigurationError(Exception):
    pass


class Train:
    def __init__(self, train_number, timeout=15):
        self.train_number = train_number
        self.timeout = timeout
        self.api_key = os.getenv("INDIAN_RAIL_API_KEY")

    def get_train_details(self):
        if not self.api_key:
            raise TrainServiceConfigurationError(
                "Indian Rail API key is not configured. "
                "Set INDIAN_RAIL_API_KEY in your environment and restart the app."
            )

        url = (
            "https://api.indianrailapi.com/api/v2/TrainSchedule/"
            f"apikey/{self.api_key}/TrainNumber/{self.train_number}"
        )
        response = requests.get(url, timeout=self.timeout)
        response.raise_for_status()

        data = response.json()
        if data.get("responseCode") != "200":
            raise LookupError(data.get("status") or "Train not found.")

        route = data.get("route") or []
        if not route:
            raise LookupError("Train route is not available.")

        return {
            "train_name": data.get("trainName") or "Unknown train",
            "train_number": data.get("trainNo") or self.train_number,
            "source": route[0].get("stationName") or "Unknown",
            "destination": route[-1].get("stationName") or "Unknown",
            "route": route,
        }
