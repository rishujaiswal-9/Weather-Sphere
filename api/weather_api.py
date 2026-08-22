import requests

from config.settings import (
    OPEN_METEO_WEATHER_URL,
    IP_LOCATION_URL,
    REQUEST_TIMEOUT,
)


class WeatherAPI:
    """
    Handles weather requests and approximate IP location.
    """

    def get_weather(
        self,
        latitude: float,
        longitude: float,
        temperature_unit: str = "celsius",
    ) -> dict:

        params = {
            "latitude": latitude,
            "longitude": longitude,

            "current": ",".join(
                [
                    "temperature_2m",
                    "relative_humidity_2m",
                    "apparent_temperature",
                    "is_day",
                    "precipitation",
                    "rain",
                    "showers",
                    "snowfall",
                    "weather_code",
                    "cloud_cover",
                    "pressure_msl",
                    "surface_pressure",
                    "wind_speed_10m",
                    "wind_direction_10m",
                    "wind_gusts_10m",
                ]
            ),

            "hourly": ",".join(
                [
                    "temperature_2m",
                    "apparent_temperature",
                    "precipitation_probability",
                    "precipitation",
                    "rain",
                    "showers",
                    "snowfall",
                    "weather_code",
                    "cloud_cover",
                    "relative_humidity_2m",
                    "wind_speed_10m",
                    "wind_direction_10m",
                    "visibility",
                ]
            ),

            "daily": ",".join(
                [
                    "weather_code",
                    "temperature_2m_max",
                    "temperature_2m_min",
                    "apparent_temperature_max",
                    "apparent_temperature_min",
                    "precipitation_sum",
                    "rain_sum",
                    "precipitation_probability_max",
                    "sunrise",
                    "sunset",
                    "uv_index_max",
                ]
            ),

            "timezone": "auto",
            "forecast_days": 7,
            "temperature_unit": temperature_unit,
            "wind_speed_unit": "kmh",
            "precipitation_unit": "mm",
        }

        response = requests.get(
            OPEN_METEO_WEATHER_URL,
            params=params,
            timeout=REQUEST_TIMEOUT,
        )

        response.raise_for_status()

        data = response.json()

        if "error" in data and data["error"]:
            reason = data.get(
                "reason",
                "Weather API returned an error.",
            )

            raise RuntimeError(reason)

        return data

    def get_current_location(self) -> dict:
        """
        Detect approximate location from IP address.

        This is NOT GPS.
        """

        response = requests.get(
            IP_LOCATION_URL,
            timeout=REQUEST_TIMEOUT,
        )

        response.raise_for_status()

        data = response.json()

        latitude = data.get("latitude")
        longitude = data.get("longitude")

        if latitude is None or longitude is None:
            raise ValueError(
                "Your approximate location could not be detected."
            )

        return {
            "city": data.get("city") or "Current Location",
            "country": data.get("country_name") or "",
            "latitude": float(latitude),
            "longitude": float(longitude),
        }