from dataclasses import dataclass


@dataclass
class CurrentWeather:
    temperature: float
    feels_like: float
    humidity: int
    precipitation: float
    rain: float
    showers: float
    snowfall: float
    weather_code: int
    cloud_cover: int
    pressure: float
    surface_pressure: float
    wind_speed: float
    wind_direction: int
    wind_gusts: float
    is_day: bool


@dataclass
class HourlyWeather:
    time: str
    temperature: float
    feels_like: float
    precipitation_probability: int
    precipitation: float
    rain: float
    showers: float
    snowfall: float
    weather_code: int
    cloud_cover: int
    humidity: int
    wind_speed: float
    wind_direction: int
    visibility: float


@dataclass
class DailyWeather:
    date: str
    weather_code: int
    temperature_max: float
    temperature_min: float
    feels_like_max: float
    feels_like_min: float
    precipitation: float
    rain: float
    precipitation_probability: int
    sunrise: str
    sunset: str
    uv_index: float


@dataclass
class WeatherData:
    city: str
    country: str
    latitude: float
    longitude: float
    timezone: str
    elevation: float
    current: CurrentWeather
    hourly: list
    daily: list


def safe_value(
    values,
    index: int,
    default=0,
):
    if not values:
        return default

    if index >= len(values):
        return default

    value = values[index]

    if value is None:
        return default

    return value


def parse_weather_data(
    raw_data: dict,
    city: str,
    country: str,
    latitude: float,
    longitude: float,
) -> WeatherData:

    current_data = raw_data.get(
        "current",
        {},
    )

    hourly_data = raw_data.get(
        "hourly",
        {},
    )

    daily_data = raw_data.get(
        "daily",
        {},
    )

    current = CurrentWeather(
        temperature=current_data.get(
            "temperature_2m",
            0,
        ),

        feels_like=current_data.get(
            "apparent_temperature",
            0,
        ),

        humidity=current_data.get(
            "relative_humidity_2m",
            0,
        ),

        precipitation=current_data.get(
            "precipitation",
            0,
        ),

        rain=current_data.get(
            "rain",
            0,
        ),

        showers=current_data.get(
            "showers",
            0,
        ),

        snowfall=current_data.get(
            "snowfall",
            0,
        ),

        weather_code=current_data.get(
            "weather_code",
            0,
        ),

        cloud_cover=current_data.get(
            "cloud_cover",
            0,
        ),

        pressure=current_data.get(
            "pressure_msl",
            0,
        ),

        surface_pressure=current_data.get(
            "surface_pressure",
            0,
        ),

        wind_speed=current_data.get(
            "wind_speed_10m",
            0,
        ),

        wind_direction=current_data.get(
            "wind_direction_10m",
            0,
        ),

        wind_gusts=current_data.get(
            "wind_gusts_10m",
            0,
        ),

        is_day=bool(
            current_data.get(
                "is_day",
                1,
            )
        ),
    )

    # ==========================================================
    # HOURLY
    # ==========================================================

    hourly = []

    times = hourly_data.get(
        "time",
        [],
    )

    for index in range(len(times)):

        hourly.append(
            HourlyWeather(
                time=safe_value(
                    times,
                    index,
                    "",
                ),

                temperature=safe_value(
                    hourly_data.get(
                        "temperature_2m"
                    ),
                    index,
                ),

                feels_like=safe_value(
                    hourly_data.get(
                        "apparent_temperature"
                    ),
                    index,
                ),

                precipitation_probability=safe_value(
                    hourly_data.get(
                        "precipitation_probability"
                    ),
                    index,
                ),

                precipitation=safe_value(
                    hourly_data.get(
                        "precipitation"
                    ),
                    index,
                ),

                rain=safe_value(
                    hourly_data.get(
                        "rain"
                    ),
                    index,
                ),

                showers=safe_value(
                    hourly_data.get(
                        "showers"
                    ),
                    index,
                ),

                snowfall=safe_value(
                    hourly_data.get(
                        "snowfall"
                    ),
                    index,
                ),

                weather_code=safe_value(
                    hourly_data.get(
                        "weather_code"
                    ),
                    index,
                ),

                cloud_cover=safe_value(
                    hourly_data.get(
                        "cloud_cover"
                    ),
                    index,
                ),

                humidity=safe_value(
                    hourly_data.get(
                        "relative_humidity_2m"
                    ),
                    index,
                ),

                wind_speed=safe_value(
                    hourly_data.get(
                        "wind_speed_10m"
                    ),
                    index,
                ),

                wind_direction=safe_value(
                    hourly_data.get(
                        "wind_direction_10m"
                    ),
                    index,
                ),

                visibility=safe_value(
                    hourly_data.get(
                        "visibility"
                    ),
                    index,
                ),
            )
        )

    # ==========================================================
    # DAILY
    # ==========================================================

    daily = []

    dates = daily_data.get(
        "time",
        [],
    )

    for index in range(len(dates)):

        daily.append(
            DailyWeather(
                date=safe_value(
                    dates,
                    index,
                    "",
                ),

                weather_code=safe_value(
                    daily_data.get(
                        "weather_code"
                    ),
                    index,
                ),

                temperature_max=safe_value(
                    daily_data.get(
                        "temperature_2m_max"
                    ),
                    index,
                ),

                temperature_min=safe_value(
                    daily_data.get(
                        "temperature_2m_min"
                    ),
                    index,
                ),

                feels_like_max=safe_value(
                    daily_data.get(
                        "apparent_temperature_max"
                    ),
                    index,
                ),

                feels_like_min=safe_value(
                    daily_data.get(
                        "apparent_temperature_min"
                    ),
                    index,
                ),

                precipitation=safe_value(
                    daily_data.get(
                        "precipitation_sum"
                    ),
                    index,
                ),

                rain=safe_value(
                    daily_data.get(
                        "rain_sum"
                    ),
                    index,
                ),

                precipitation_probability=safe_value(
                    daily_data.get(
                        "precipitation_probability_max"
                    ),
                    index,
                ),

                sunrise=safe_value(
                    daily_data.get(
                        "sunrise"
                    ),
                    index,
                    "",
                ),

                sunset=safe_value(
                    daily_data.get(
                        "sunset"
                    ),
                    index,
                    "",
                ),

                uv_index=safe_value(
                    daily_data.get(
                        "uv_index_max"
                    ),
                    index,
                ),
            )
        )

    return WeatherData(
        city=city,
        country=country,
        latitude=float(latitude),
        longitude=float(longitude),
        timezone=raw_data.get(
            "timezone",
            "",
        ),
        elevation=float(
            raw_data.get(
                "elevation",
                0,
            )
        ),
        current=current,
        hourly=hourly,
        daily=daily,
    )