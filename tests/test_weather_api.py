from models.weather_model import (
    parse_weather_data,
)


def test_weather_parser():

    sample = {

        "timezone": "Asia/Kolkata",

        "elevation": 50,

        "current": {

            "temperature_2m": 32,

            "relative_humidity_2m": 60,

            "apparent_temperature": 35,

            "is_day": 1,

            "precipitation": 0,

            "rain": 0,

            "showers": 0,

            "snowfall": 0,

            "weather_code": 0,

            "cloud_cover": 10,

            "pressure_msl": 1008,

            "surface_pressure": 1005,

            "wind_speed_10m": 12,

            "wind_direction_10m": 90,

            "wind_gusts_10m": 20,

        },

        "hourly": {

            "time": [
                "2026-08-22T10:00"
            ],

            "temperature_2m": [
                32
            ],

            "apparent_temperature": [
                35
            ],

            "precipitation_probability": [
                10
            ],

            "precipitation": [
                0
            ],

            "rain": [
                0
            ],

            "showers": [
                0
            ],

            "snowfall": [
                0
            ],

            "weather_code": [
                0
            ],

            "cloud_cover": [
                10
            ],

            "relative_humidity_2m": [
                60
            ],

            "wind_speed_10m": [
                12
            ],

            "wind_direction_10m": [
                90
            ],

            "visibility": [
                10000
            ],
        },

        "daily": {

            "time": [
                "2026-08-22"
            ],

            "weather_code": [
                0
            ],

            "temperature_2m_max": [
                35
            ],

            "temperature_2m_min": [
                26
            ],

            "apparent_temperature_max": [
                37
            ],

            "apparent_temperature_min": [
                27
            ],

            "precipitation_sum": [
                1
            ],

            "rain_sum": [
                1
            ],

            "precipitation_probability_max": [
                20
            ],

            "sunrise": [
                "2026-08-22T05:20"
            ],

            "sunset": [
                "2026-08-22T18:30"
            ],

            "uv_index_max": [
                8
            ],
        },
    }

    weather = parse_weather_data(
        sample,
        "Patna",
        "India",
        25.5941,
        85.1376,
    )

    assert weather.city == "Patna"

    assert (
        weather.current.temperature
        == 32
    )

    assert (
        weather.current.humidity
        == 60
    )

    assert len(
        weather.hourly
    ) == 1

    assert len(
        weather.daily
    ) == 1