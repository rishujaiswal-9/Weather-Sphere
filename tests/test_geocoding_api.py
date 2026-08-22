from api.geocoding_api import (
    GeocodingAPI,
)


def test_empty_city():

    api = GeocodingAPI()

    try:

        api.search_city("")

        assert False

    except ValueError:

        assert True


def test_short_city():

    api = GeocodingAPI()

    try:

        api.search_city("A")

        assert False

    except ValueError:

        assert True