import re
from urllib.parse import unquote


COORDINATE_PATTERN = re.compile(
    r"(?<!\d)"
    r"(-?\d+(?:\.\d+)?)"
    r"\s*[, ]\s*"
    r"(-?\d+(?:\.\d+)?)"
    r"(?!\d)"
)


def validate_coordinates(
    latitude: float,
    longitude: float,
):
    if not -90 <= latitude <= 90:
        raise ValueError(
            "Latitude must be between -90 and 90."
        )

    if not -180 <= longitude <= 180:
        raise ValueError(
            "Longitude must be between -180 and 180."
        )


def extract_coordinates(
    text: str,
):
    """
    Extract coordinates from:

    25.5941, 85.1376

    or Google Maps URLs such as:

    https://www.google.com/maps/@25.5941,85.1376,15z
    """

    text = unquote(
        text.strip()
    )

    # Google Maps @latitude,longitude
    at_pattern = re.search(
        r"@(-?\d+(?:\.\d+)?),"
        r"(-?\d+(?:\.\d+)?)",
        text,
    )

    if at_pattern:

        latitude = float(
            at_pattern.group(1)
        )

        longitude = float(
            at_pattern.group(2)
        )

        validate_coordinates(
            latitude,
            longitude,
        )

        return latitude, longitude

    # q=latitude,longitude
    query_pattern = re.search(
        r"[?&](?:q|query)=(-?\d+(?:\.\d+)?),"
        r"(-?\d+(?:\.\d+)?)",
        text,
    )

    if query_pattern:

        latitude = float(
            query_pattern.group(1)
        )

        longitude = float(
            query_pattern.group(2)
        )

        validate_coordinates(
            latitude,
            longitude,
        )

        return latitude, longitude

    # Plain coordinates
    match = COORDINATE_PATTERN.search(
        text
    )

    if match:

        latitude = float(
            match.group(1)
        )

        longitude = float(
            match.group(2)
        )

        validate_coordinates(
            latitude,
            longitude,
        )

        return latitude, longitude

    return None


def detect_location_type(
    text: str,
) -> str:

    text = text.strip()

    if not text:
        return "empty"

    if extract_coordinates(text):
        if (
            "google.com/maps" in text
            or "maps.google.com" in text
        ):
            return "google_maps"

        return "coordinates"

    return "city"


def parse_location_input(
    text: str,
) -> dict:

    text = text.strip()

    if not text:
        raise ValueError(
            "Please enter a location."
        )

    coordinates = extract_coordinates(
        text
    )

    if coordinates:

        latitude, longitude = coordinates

        location_type = detect_location_type(
            text
        )

        return {
            "type": location_type,
            "latitude": latitude,
            "longitude": longitude,
        }

    return {
        "type": "city",
        "city": text,
    }