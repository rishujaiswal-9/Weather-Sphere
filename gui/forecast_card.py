import tkinter as tk
from tkinter import ttk

from utils.helpers import (
    format_hour,
    format_date,
    format_time,
    degrees_to_direction,
)

from utils.weather_codes import (
    get_weather_icon,
    get_weather_description,
)


class ForecastCard(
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
            padding=20,
            **kwargs,
        )

        self._create_widgets()

    def _create_widgets(self):

        self.hourly_title = ttk.Label(
            self,
            text="Hourly Forecast",
            style="Section.TLabel",
        )

        self.hourly_title.pack(
            anchor="w",
            pady=(
                0,
                12,
            ),
        )

        # =====================================================
        # HOURLY SCROLL AREA
        # =====================================================

        hourly_container = tk.Frame(
            self,
            bg="#18263d",
        )

        hourly_container.pack(
            fill="x"
        )

        self.hourly_canvas = tk.Canvas(
            hourly_container,
            bg="#18263d",
            highlightthickness=0,
            height=175,
        )

        self.hourly_scrollbar = ttk.Scrollbar(
            hourly_container,
            orient="horizontal",
            command=self.hourly_canvas.xview,
        )

        self.hourly_canvas.configure(
            xscrollcommand=(
                self.hourly_scrollbar.set
            )
        )

        self.hourly_canvas.pack(
            fill="x",
            side="top",
        )

        self.hourly_scrollbar.pack(
            fill="x",
            side="bottom",
        )

        self.hourly_inner = tk.Frame(
            self.hourly_canvas,
            bg="#18263d",
        )

        self.hourly_window = (
            self.hourly_canvas.create_window(
                (
                    0,
                    0,
                ),
                window=self.hourly_inner,
                anchor="nw",
            )
        )

        self.hourly_inner.bind(
            "<Configure>",
            lambda event: (
                self.hourly_canvas.configure(
                    scrollregion=(
                        self.hourly_canvas.bbox(
                            "all"
                        )
                    )
                )
            ),
        )

        # =====================================================
        # DIVIDER
        # =====================================================

        divider = tk.Frame(
            self,
            bg="#263751",
            height=1,
        )

        divider.pack(
            fill="x",
            pady=20,
        )

        # =====================================================
        # DAILY
        # =====================================================

        self.daily_title = ttk.Label(
            self,
            text="7-Day Forecast",
            style="Section.TLabel",
        )

        self.daily_title.pack(
            anchor="w",
            pady=(
                0,
                12,
            ),
        )

        daily_container = tk.Frame(
            self,
            bg="#18263d",
        )

        daily_container.pack(
            fill="both",
            expand=True,
        )

        self.daily_canvas = tk.Canvas(
            daily_container,
            bg="#18263d",
            highlightthickness=0,
        )

        self.daily_scrollbar = ttk.Scrollbar(
            daily_container,
            orient="vertical",
            command=self.daily_canvas.yview,
        )

        self.daily_canvas.configure(
            yscrollcommand=(
                self.daily_scrollbar.set
            )
        )

        self.daily_scrollbar.pack(
            side="right",
            fill="y",
        )

        self.daily_canvas.pack(
            side="left",
            fill="both",
            expand=True,
        )

        self.daily_inner = tk.Frame(
            self.daily_canvas,
            bg="#18263d",
        )

        self.daily_window = (
            self.daily_canvas.create_window(
                (
                    0,
                    0,
                ),
                window=self.daily_inner,
                anchor="nw",
            )
        )

        self.daily_inner.bind(
            "<Configure>",
            lambda event: (
                self.daily_canvas.configure(
                    scrollregion=(
                        self.daily_canvas.bbox(
                            "all"
                        )
                    )
                )
            ),
        )

    def clear_frame(
        self,
        frame,
    ):

        for widget in frame.winfo_children():
            widget.destroy()

    def update_forecast(
        self,
        hourly_data,
        daily_data,
        temperature_unit,
    ):

        self.clear_frame(
            self.hourly_inner
        )

        self.clear_frame(
            self.daily_inner
        )

        unit = (
            "°C"
            if temperature_unit == "celsius"
            else "°F"
        )

        # =====================================================
        # HOURLY
        # =====================================================

        for index, hour in enumerate(
            hourly_data[:24]
        ):

            box = tk.Frame(
                self.hourly_inner,
                bg="#111b2e",
                width=105,
                height=155,
            )

            box.grid(
                row=0,
                column=index,
                padx=5,
                pady=5,
            )

            box.grid_propagate(
                False
            )

            tk.Label(
                box,
                text=format_hour(
                    hour.time
                ),
                bg="#111b2e",
                fg="#a8b5c7",
                font=(
                    "Segoe UI",
                    9,
                    "bold",
                ),
            ).pack(
                pady=(
                    10,
                    3,
                )
            )

            tk.Label(
                box,
                text=get_weather_icon(
                    hour.weather_code
                ),
                bg="#111b2e",
                fg="#f8fafc",
                font=(
                    "Segoe UI",
                    25,
                ),
            ).pack()

            tk.Label(
                box,
                text=(
                    f"{hour.temperature:.0f}"
                    f"{unit}"
                ),
                bg="#111b2e",
                fg="#f8fafc",
                font=(
                    "Segoe UI",
                    12,
                    "bold",
                ),
            ).pack()

            tk.Label(
                box,
                text=(
                    f"💧 "
                    f"{hour.precipitation_probability}%"
                ),
                bg="#111b2e",
                fg="#38bdf8",
                font=(
                    "Segoe UI",
                    8,
                ),
            ).pack(
                pady=(
                    3,
                    0,
                )
            )

            tk.Label(
                box,
                text=(
                    f"💨 "
                    f"{hour.wind_speed:.0f}"
                ),
                bg="#111b2e",
                fg="#a8b5c7",
                font=(
                    "Segoe UI",
                    8,
                ),
            ).pack()

        self.hourly_canvas.configure(
            scrollregion=(
                self.hourly_canvas.bbox(
                    "all"
                )
            )
        )

        # =====================================================
        # DAILY
        # =====================================================

        for index, day in enumerate(
            daily_data
        ):

            row = tk.Frame(
                self.daily_inner,
                bg="#111b2e",
            )

            row.grid(
                row=index,
                column=0,
                sticky="ew",
                pady=4,
            )

            self.daily_inner.columnconfigure(
                0,
                weight=1,
            )

            # Date
            tk.Label(
                row,
                text=format_date(
                    day.date
                ),
                width=14,
                anchor="w",
                bg="#111b2e",
                fg="#f8fafc",
                font=(
                    "Segoe UI",
                    9,
                    "bold",
                ),
            ).grid(
                row=0,
                column=0,
                padx=10,
                pady=9,
            )

            # Icon
            tk.Label(
                row,
                text=get_weather_icon(
                    day.weather_code
                ),
                bg="#111b2e",
                fg="#f8fafc",
                font=(
                    "Segoe UI",
                    18,
                ),
            ).grid(
                row=0,
                column=1,
            )

            # Condition
            tk.Label(
                row,
                text=get_weather_description(
                    day.weather_code
                ),
                width=22,
                anchor="w",
                bg="#111b2e",
                fg="#a8b5c7",
                font=(
                    "Segoe UI",
                    8,
                ),
            ).grid(
                row=0,
                column=2,
                padx=10,
            )

            # Temperature
            tk.Label(
                row,
                text=(
                    f"{day.temperature_max:.0f}{unit}"
                    f" / "
                    f"{day.temperature_min:.0f}{unit}"
                ),
                bg="#111b2e",
                fg="#f8fafc",
                font=(
                    "Segoe UI",
                    9,
                    "bold",
                ),
            ).grid(
                row=0,
                column=3,
                padx=10,
            )

            # Rain
            tk.Label(
                row,
                text=(
                    f"🌧 "
                    f"{day.precipitation:.1f} mm"
                ),
                bg="#111b2e",
                fg="#38bdf8",
                font=(
                    "Segoe UI",
                    8,
                ),
            ).grid(
                row=0,
                column=4,
                padx=10,
            )

            # Rain probability
            tk.Label(
                row,
                text=(
                    f"💧 "
                    f"{day.precipitation_probability}%"
                ),
                bg="#111b2e",
                fg="#38bdf8",
                font=(
                    "Segoe UI",
                    8,
                ),
            ).grid(
                row=0,
                column=5,
                padx=10,
            )

            # UV
            tk.Label(
                row,
                text=(
                    f"☀ UV "
                    f"{day.uv_index:.1f}"
                ),
                bg="#111b2e",
                fg="#f59e0b",
                font=(
                    "Segoe UI",
                    8,
                ),
            ).grid(
                row=0,
                column=6,
                padx=10,
            )

            # Sunrise
            tk.Label(
                row,
                text=(
                    f"🌅 "
                    f"{format_time(day.sunrise)}"
                ),
                bg="#111b2e",
                fg="#a8b5c7",
                font=(
                    "Segoe UI",
                    8,
                ),
            ).grid(
                row=0,
                column=7,
                padx=10,
            )

            # Sunset
            tk.Label(
                row,
                text=(
                    f"🌇 "
                    f"{format_time(day.sunset)}"
                ),
                bg="#111b2e",
                fg="#a8b5c7",
                font=(
                    "Segoe UI",
                    8,
                ),
            ).grid(
                row=0,
                column=8,
                padx=10,
            )

        self.daily_canvas.configure(
            scrollregion=(
                self.daily_canvas.bbox(
                    "all"
                )
            )
        )