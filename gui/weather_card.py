import tkinter as tk
from tkinter import ttk

from utils.weather_codes import (
    get_weather_description,
    get_weather_icon,
)

from utils.helpers import (
    degrees_to_direction,
    format_time,
)


class WeatherCard(
    ttk.Frame
):

    def __init__(
        self,
        parent,
        **kwargs,
    ):

        super().__init__(
            parent,
            style="Card.TFrame",
            padding=24,
            **kwargs,
        )

        self._create_widgets()

    def _create_widgets(self):

        # =====================================================
        # LOCATION
        # =====================================================

        self.location_label = ttk.Label(
            self,
            text="Search for a location",
            style="Location.TLabel",
        )

        self.location_label.pack(
            anchor="center"
        )

        self.coordinates_label = ttk.Label(
            self,
            text="",
            style="Small.TLabel",
        )

        self.coordinates_label.pack(
            pady=(
                4,
                12,
            )
        )

        # =====================================================
        # ICON
        # =====================================================

        self.icon_label = tk.Label(
            self,
            text="☀",
            bg="#18263d",
            fg="#f8fafc",
            font=(
                "Segoe UI Symbol",
                52,
            ),
        )

        self.icon_label.pack()

        # =====================================================
        # TEMPERATURE
        # =====================================================

        self.temperature_label = ttk.Label(
            self,
            text="--°",
            style="Temperature.TLabel",
        )

        self.temperature_label.pack()

        self.condition_label = ttk.Label(
            self,
            text="Waiting for weather...",
            style="Condition.TLabel",
        )

        self.condition_label.pack()

        # =====================================================
        # DAY/NIGHT
        # =====================================================

        self.day_status_label = ttk.Label(
            self,
            text="",
            style="Small.TLabel",
        )

        self.day_status_label.pack(
            pady=(
                6,
                18,
            )
        )

        # =====================================================
        # METRICS
        # =====================================================

        self.metrics_frame = ttk.Frame(
            self,
            style="Card.TFrame",
        )

        self.metrics_frame.pack(
            fill="x"
        )

        metrics = [
            (
                "feels",
                "🌡 Feels Like",
            ),
            (
                "humidity",
                "💧 Humidity",
            ),
            (
                "precipitation",
                "🌧 Precipitation",
            ),
            (
                "rain",
                "🌧 Rain",
            ),
            (
                "clouds",
                "☁ Cloud Cover",
            ),
            (
                "pressure",
                "🧭 Pressure",
            ),
            (
                "surface_pressure",
                "📊 Surface Pressure",
            ),
            (
                "wind",
                "💨 Wind",
            ),
            (
                "wind_direction",
                "🧭 Wind Direction",
            ),
            (
                "gust",
                "💨 Wind Gust",
            ),
            (
                "visibility",
                "👁 Visibility",
            ),
            (
                "uv",
                "☀ UV Index",
            ),
            (
                "sunrise",
                "🌅 Sunrise",
            ),
            (
                "sunset",
                "🌇 Sunset",
            ),
        ]

        self.metric_labels = {}

        for index, (
            key,
            title,
        ) in enumerate(metrics):

            row = index // 2
            column = index % 2

            self.metrics_frame.columnconfigure(
                column,
                weight=1,
            )

            box = tk.Frame(
                self.metrics_frame,
                bg="#18263d",
            )

            box.grid(
                row=row,
                column=column,
                padx=7,
                pady=6,
                sticky="ew",
            )

            title_label = tk.Label(
                box,
                text=title,
                bg="#18263d",
                fg="#718096",
                font=(
                    "Segoe UI",
                    8,
                ),
            )

            title_label.pack(
                anchor="w"
            )

            value_label = tk.Label(
                box,
                text="--",
                bg="#18263d",
                fg="#f8fafc",
                font=(
                    "Segoe UI",
                    10,
                    "bold",
                ),
            )

            value_label.pack(
                anchor="w",
                pady=(
                    2,
                    0,
                ),
            )

            self.metric_labels[key] = (
                value_label
            )

    def update_weather(
        self,
        weather,
        temperature_unit,
        uv_index,
        visibility_km,
    ):

        current = weather.current

        if temperature_unit == "celsius":
            unit = "°C"
        else:
            unit = "°F"

        description = (
            get_weather_description(
                current.weather_code
            )
        )

        icon = get_weather_icon(
            current.weather_code
        )

        location = weather.city

        if weather.country:
            location += (
                f", {weather.country}"
            )

        self.location_label.config(
            text=location
        )

        self.coordinates_label.config(
            text=(
                f"📍 "
                f"{weather.latitude:.5f}, "
                f"{weather.longitude:.5f}"
            )
        )

        self.icon_label.config(
            text=icon
        )

        self.temperature_label.config(
            text=(
                f"{current.temperature:.0f}"
                f"{unit}"
            )
        )

        self.condition_label.config(
            text=description
        )

        day_text = (
            "☀ Daytime"
            if current.is_day
            else "🌙 Nighttime"
        )

        self.day_status_label.config(
            text=day_text
        )

        self.metric_labels[
            "feels"
        ].config(
            text=(
                f"{current.feels_like:.1f}"
                f"{unit}"
            )
        )

        self.metric_labels[
            "humidity"
        ].config(
            text=f"{current.humidity}%"
        )

        self.metric_labels[
            "precipitation"
        ].config(
            text=(
                f"{current.precipitation:.1f} mm"
            )
        )

        self.metric_labels[
            "rain"
        ].config(
            text=f"{current.rain:.1f} mm"
        )

        self.metric_labels[
            "clouds"
        ].config(
            text=f"{current.cloud_cover}%"
        )

        self.metric_labels[
            "pressure"
        ].config(
            text=f"{current.pressure:.0f} hPa"
        )

        self.metric_labels[
            "surface_pressure"
        ].config(
            text=(
                f"{current.surface_pressure:.0f} hPa"
            )
        )

        self.metric_labels[
            "wind"
        ].config(
            text=(
                f"{current.wind_speed:.1f} km/h"
            )
        )

        direction = (
            degrees_to_direction(
                current.wind_direction
            )
        )

        self.metric_labels[
            "wind_direction"
        ].config(
            text=(
                f"{direction} "
                f"({current.wind_direction}°)"
            )
        )

        self.metric_labels[
            "gust"
        ].config(
            text=(
                f"{current.wind_gusts:.1f} km/h"
            )
        )

        self.metric_labels[
            "visibility"
        ].config(
            text=f"{visibility_km:.1f} km"
        )

        self.metric_labels[
            "uv"
        ].config(
            text=f"{uv_index:.1f}"
        )