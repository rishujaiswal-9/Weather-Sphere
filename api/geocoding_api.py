import requests

from config.settings import (
    OPEN_METEO_GEOCODING_URL,
    REQUEST_TIMEOUT,
)


class GeocodingAPI:
    """
    Handles city/place name -> latitude/longitude conversion
    using Open-Meteo's Geocoding API.
    """

    def search_city(self, city_name: str, count: int = 10) -> list:
        city_name = city_name.strip()

        if len(city_name) < 2:
            raise ValueError(
                "Please enter at least 2 characters for the location."
            )

        params = {
            "name": city_name,
            "count": count,
            "language": "en",
            "format": "json",
        }

        response = requests.get(
            OPEN_METEO_GEOCODING_URL,
            params=params,
            timeout=REQUEST_TIMEOUT,
        )

        response.raise_for_status()

        data = response.json()

        return data.get("results", [])

    def get_best_city_match(self, city_name: str) -> dict:
        results = self.search_city(city_name)

        if not results:
            raise ValueError(
                f"No location found for '{city_name}'."
            )

        return results[0]