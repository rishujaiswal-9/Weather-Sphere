from datetime import datetime


def format_hour(
    time_string: str,
) -> str:

    try:
        value = datetime.fromisoformat(
            time_string
        )

        return value.strftime(
            "%I %p"
        ).lstrip("0")

    except (
        ValueError,
        TypeError,
    ):
        return time_string


def format_time(
    time_string: str,
) -> str:

    try:
        value = datetime.fromisoformat(
            time_string
        )

        return value.strftime(
            "%I:%M %p"
        ).lstrip("0")

    except (
        ValueError,
        TypeError,
    ):
        return time_string


def format_date(
    date_string: str,
) -> str:

    try:
        value = datetime.fromisoformat(
            date_string
        )

        return value.strftime(
            "%a, %b %d"
        )

    except (
        ValueError,
        TypeError,
    ):
        return date_string


def format_number(
    value,
    decimals: int = 1,
) -> str:

    try:
        return f"{float(value):.{decimals}f}"

    except (
        ValueError,
        TypeError,
    ):
        return "--"


def degrees_to_direction(
    degrees: float,
) -> str:

    directions = [
        "N",
        "NE",
        "E",
        "SE",
        "S",
        "SW",
        "W",
        "NW",
    ]

    try:
        index = round(
            float(degrees) / 45
        ) % 8

        return directions[index]

    except (
        ValueError,
        TypeError,
    ):
        return "--"


def safe_float(
    value,
):
    try:
        return float(value)
    except (
        ValueError,
        TypeError,
    ):
        return None