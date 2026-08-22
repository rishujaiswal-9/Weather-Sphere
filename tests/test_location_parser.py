from utils.location_parser import (
    extract_coordinates,
    parse_location_input,
    detect_location_type,
)


def test_plain_coordinates():

    coordinates = extract_coordinates(
        "25.5941, 85.1376"
    )

    assert coordinates == (
        25.5941,
        85.1376,
    )


def test_google_maps_url():

    url = (
        "https://www.google.com/maps/"
        "@25.5941,85.1376,15z"
    )

    coordinates = extract_coordinates(
        url
    )

    assert coordinates == (
        25.5941,
        85.1376,
    )


def test_google_maps_query():

    url = (
        "https://www.google.com/maps"
        "?q=25.5941,85.1376"
    )

    coordinates = extract_coordinates(
        url
    )

    assert coordinates == (
        25.5941,
        85.1376,
    )


def test_city():

    result = parse_location_input(
        "Patna"
    )

    assert result["type"] == "city"
    assert result["city"] == "Patna"


def test_google_maps_type():

    result = parse_location_input(
        "https://www.google.com/maps/"
        "@25.5941,85.1376,15z"
    )

    assert result["type"] == "google_maps"


def test_invalid_latitude():

    try:

        extract_coordinates(
            "100, 80"
        )

        assert False

    except ValueError:

        assert True