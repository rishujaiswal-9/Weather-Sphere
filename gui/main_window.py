import threading
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from api.weather_api import WeatherAPI
from api.geocoding_api import GeocodingAPI

from models.weather_model import (
    parse_weather_data,
)

from gui.styles import (
    configure_styles,
    BG,
    SURFACE,
    SURFACE_2,
    CARD,
    PRIMARY,
    TEXT,
    TEXT_SECONDARY,
)

from gui.weather_card import (
    WeatherCard,
)

from gui.forecast_card import (
    ForecastCard,
)

from config.settings import (
    APP_NAME,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    MIN_WINDOW_WIDTH,
    MIN_WINDOW_HEIGHT,
    DEFAULT_CITY,
    DEFAULT_TEMPERATURE_UNIT,
    AUTO_REFRESH_MS,
    APP_VERSION,
    OPEN_METEO_WEBSITE,
)

from utils.location_parser import (
    parse_location_input,
)

from utils.helpers import (
    format_time,
)


class WeatherApp(tk.Tk):

    def __init__(self):

        super().__init__()

        self.title(
            APP_NAME
        )

        self.geometry(
            f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}"
        )

        self.minsize(
            MIN_WINDOW_WIDTH,
            MIN_WINDOW_HEIGHT,
        )

        self.configure(
            bg=BG
        )

        configure_styles(
            self
        )

        self.weather_api = (
            WeatherAPI()
        )

        self.geocoding_api = (
            GeocodingAPI()
        )

        self.temperature_unit = (
            DEFAULT_TEMPERATURE_UNIT
        )

        self.current_city = ""
        self.current_country = ""

        self.current_latitude = None
        self.current_longitude = None

        self.current_weather = None

        self.last_input = ""

        self._create_gui()

        self.protocol(
            "WM_DELETE_WINDOW",
            self._on_close,
        )

        self.search_entry.insert(
            0,
            DEFAULT_CITY,
        )

        self.after(
            500,
            self.search_weather,
        )

        self.after(
            AUTO_REFRESH_MS,
            self.auto_refresh,
        )

    # ==========================================================
    # MAIN GUI
    # ==========================================================

    def _create_gui(self):

        # Main scrollable canvas
        self.main_canvas = tk.Canvas(
            self,
            bg=BG,
            highlightthickness=0,
        )

        self.main_scrollbar = ttk.Scrollbar(
            self,
            orient="vertical",
            command=self.main_canvas.yview,
        )

        self.main_canvas.configure(
            yscrollcommand=(
                self.main_scrollbar.set
            )
        )

        self.main_scrollbar.pack(
            side="right",
            fill="y",
        )

        self.main_canvas.pack(
            side="left",
            fill="both",
            expand=True,
        )

        self.main_frame = ttk.Frame(
            self.main_canvas,
            style="App.TFrame",
            padding=28,
        )

        self.main_window = (
            self.main_canvas.create_window(
                (
                    0,
                    0,
                ),
                window=self.main_frame,
                anchor="nw",
            )
        )

        self.main_frame.bind(
            "<Configure>",
            self._update_scroll_region,
        )

        self.main_canvas.bind(
            "<Configure>",
            self._resize_main_frame,
        )

        self._create_header()

        self._create_search_section()

        self._create_status_section()

        self._create_location_info()

        self._create_main_content()

        self._create_footer()

    # ==========================================================
    # HEADER
    # ==========================================================

    def _create_header(self):

        header = ttk.Frame(
            self.main_frame,
            style="App.TFrame",
        )

        header.pack(
            fill="x",
            pady=(
                0,
                20,
            ),
        )

        left = ttk.Frame(
            header,
            style="App.TFrame",
        )

        left.pack(
            side="left"
        )

        title = ttk.Label(
            left,
            text="🌤 WeatherSphere",
            style="Title.TLabel",
        )

        title.pack(
            anchor="w"
        )

        subtitle = ttk.Label(
            left,
            text=(
                "Beautiful weather information "
                "for anywhere on Earth"
            ),
            style="Subtitle.TLabel",
        )

        subtitle.pack(
            anchor="w",
            pady=(
                4,
                0,
            ),
        )

        controls = ttk.Frame(
            header,
            style="App.TFrame",
        )

        controls.pack(
            side="right"
        )

        self.unit_button = ttk.Button(
            controls,
            text="°C / °F",
            command=self.toggle_temperature_unit,
            style="Secondary.TButton",
        )

        self.unit_button.pack(
            side="left",
            padx=4,
        )

        self.refresh_button = ttk.Button(
            controls,
            text="↻ Refresh",
            command=self.refresh_weather,
            style="Secondary.TButton",
        )

        self.refresh_button.pack(
            side="left",
            padx=4,
        )

        self.location_button = ttk.Button(
            controls,
            text="📍 My Location",
            command=self.load_current_location,
            style="Primary.TButton",
        )

        self.location_button.pack(
            side="left",
            padx=4,
        )

    # ==========================================================
    # SEARCH
    # ==========================================================

    def _create_search_section(self):

        search_card = tk.Frame(
            self.main_frame,
            bg=SURFACE,
        )

        search_card.pack(
            fill="x",
            pady=(
                0,
                12,
            ),
        )

        search_inner = tk.Frame(
            search_card,
            bg=SURFACE,
        )

        search_inner.pack(
            fill="x",
            padx=18,
            pady=18,
        )

        search_title = tk.Label(
            search_inner,
            text="Search location",
            bg=SURFACE,
            fg=TEXT,
            font=(
                "Segoe UI",
                11,
                "bold",
            ),
        )

        search_title.pack(
            anchor="w"
        )

        help_text = tk.Label(
            search_inner,
            text=(
                "City • Latitude, Longitude • "
                "Google Maps URL"
            ),
            bg=SURFACE,
            fg=TEXT_SECONDARY,
            font=(
                "Segoe UI",
                8,
            ),
        )

        help_text.pack(
            anchor="w",
            pady=(
                3,
                10,
            ),
        )

        search_row = tk.Frame(
            search_inner,
            bg=SURFACE,
        )

        search_row.pack(
            fill="x"
        )

        self.search_entry = ttk.Entry(
            search_row,
            style="Search.TEntry",
        )

        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
        )

        self.search_entry.bind(
            "<Return>",
            lambda event:
                self.search_weather(),
        )

        search_button = ttk.Button(
            search_row,
            text="🔍 Search",
            command=self.search_weather,
            style="Primary.TButton",
        )

        search_button.pack(
            side="left",
            padx=(
                10,
                0,
            ),
        )

        examples = tk.Label(
            search_inner,
            text=(
                "Examples:  Patna    |    "
                "25.5941, 85.1376    |    "
                "Paste a Google Maps location URL"
            ),
            bg=SURFACE,
            fg=TEXT_SECONDARY,
            font=(
                "Segoe UI",
                8,
            ),
        )

        examples.pack(
            anchor="w",
            pady=(
                8,
                0,
            ),
        )

    # ==========================================================
    # STATUS
    # ==========================================================

    def _create_status_section(self):

        status_frame = tk.Frame(
            self.main_frame,
            bg=BG,
        )

        status_frame.pack(
            fill="x",
            pady=(
                0,
                12,
            ),
        )

        self.status_label = tk.Label(
            status_frame,
            text="Ready",
            bg=BG,
            fg=TEXT_SECONDARY,
            font=(
                "Segoe UI",
                9,
            ),
        )

        self.status_label.pack(
            side="left"
        )

        self.last_update_label = tk.Label(
            status_frame,
            text="",
            bg=BG,
            fg=TEXT_SECONDARY,
            font=(
                "Segoe UI",
                9,
            ),
        )

        self.last_update_label.pack(
            side="right"
        )

    # ==========================================================
    # LOCATION INFO
    # ==========================================================

    def _create_location_info(self):

        info_frame = tk.Frame(
            self.main_frame,
            bg=SURFACE_2,
        )

        info_frame.pack(
            fill="x",
            pady=(
                0,
                15,
            ),
        )

        self.location_source_label = tk.Label(
            info_frame,
            text=(
                "Location source: Waiting..."
            ),
            bg=SURFACE_2,
            fg=TEXT_SECONDARY,
            font=(
                "Segoe UI",
                8,
            ),
        )

        self.location_source_label.pack(
            side="left",
            padx=14,
            pady=9,
        )

        self.timezone_label = tk.Label(
            info_frame,
            text="Timezone: --",
            bg=SURFACE_2,
            fg=TEXT_SECONDARY,
            font=(
                "Segoe UI",
                8,
            ),
        )

        self.timezone_label.pack(
            side="right",
            padx=14,
            pady=9,
        )

    # ==========================================================
    # CONTENT
    # ==========================================================

    def _create_main_content(self):

        content = ttk.Frame(
            self.main_frame,
            style="App.TFrame",
        )

        content.pack(
            fill="both",
            expand=True,
        )

        content.columnconfigure(
            0,
            weight=5,
        )

        content.columnconfigure(
            1,
            weight=6,
        )

        content.rowconfigure(
            0,
            weight=1,
        )

        left_frame = ttk.Frame(
            content,
            style="App.TFrame",
        )

        left_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(
                0,
                8,
            ),
        )

        right_frame = ttk.Frame(
            content,
            style="App.TFrame",
        )

        right_frame.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(
                8,
                0,
            ),
        )

        self.weather_card = WeatherCard(
            left_frame
        )

        self.weather_card.pack(
            fill="both",
            expand=True,
        )

        self.forecast_card = ForecastCard(
            right_frame
        )

        self.forecast_card.pack(
            fill="both",
            expand=True,
        )

    # ==========================================================
    # FOOTER
    # ==========================================================

    def _create_footer(self):

        footer = tk.Frame(
            self.main_frame,
            bg=BG,
        )

        footer.pack(
            fill="x",
            pady=(
                20,
                5,
            ),
        )

        attribution = tk.Label(
            footer,
            text=(
                "Weather data provided by "
                "Open-Meteo.com"
            ),
            bg=BG,
            fg=TEXT_SECONDARY,
            cursor="hand2",
            font=(
                "Segoe UI",
                8,
                "underline",
            ),
        )

        attribution.pack(
            side="left"
        )

        attribution.bind(
            "<Button-1>",
            lambda event:
                self._open_open_meteo(),
        )

        version = tk.Label(
            footer,
            text=f"v{APP_VERSION}",
            bg=BG,
            fg=TEXT_SECONDARY,
            font=(
                "Segoe UI",
                8,
            ),
        )

        version.pack(
            side="right"
        )

    # ==========================================================
    # LOCATION SEARCH
    # ==========================================================

    def search_weather(self):

        text = (
            self.search_entry
            .get()
            .strip()
        )

        if not text:

            messagebox.showwarning(
                "Location Required",
                "Please enter a city, coordinates, "
                "or Google Maps URL.",
            )

            return

        self.last_input = text

        try:

            location = (
                parse_location_input(
                    text
                )
            )

        except ValueError as error:

            messagebox.showerror(
                "Invalid Location",
                str(error),
            )

            return

        self._set_loading(
            True
        )

        thread = threading.Thread(
            target=self._fetch_location_weather,
            args=(location,),
            daemon=True,
        )

        thread.start()

    def _fetch_location_weather(
        self,
        location,
    ):

        try:

            location_type = (
                location["type"]
            )

            if location_type == "city":

                city = location["city"]

                result = (
                    self.geocoding_api
                    .get_best_city_match(
                        city
                    )
                )

                latitude = float(
                    result["latitude"]
                )

                longitude = float(
                    result["longitude"]
                )

                city_name = (
                    result.get(
                        "name",
                        city,
                    )
                )

                country = (
                    result.get(
                        "country",
                        "",
                    )
                )

                admin1 = (
                    result.get(
                        "admin1",
                        "",
                    )
                )

                if (
                    admin1
                    and admin1 != country
                ):
                    display_country = (
                        f"{country}, {admin1}"
                    )
                else:
                    display_country = country

                source = (
                    "City/place search"
                )

            else:

                latitude = (
                    location["latitude"]
                )

                longitude = (
                    location["longitude"]
                )

                city_name = (
                    "Selected Coordinates"
                )

                display_country = ""

                if (
                    location_type
                    == "google_maps"
                ):
                    source = (
                        "Google Maps coordinates"
                    )
                else:
                    source = (
                        "Direct coordinates"
                    )

            raw_weather = (
                self.weather_api
                .get_weather(
                    latitude,
                    longitude,
                    self.temperature_unit,
                )
            )

            weather = (
                parse_weather_data(
                    raw_weather,
                    city_name,
                    display_country,
                    latitude,
                    longitude,
                )
            )

            self.after(
                0,
                lambda:
                self._display_weather(
                    weather,
                    source,
                ),
            )

        except requests_error_types() as error:

            self.after(
                0,
                lambda:
                self._handle_error(
                    f"Network error:\n{error}"
                ),
            )

        except Exception as error:

            self.after(
                0,
                lambda:
                self._handle_error(
                    str(error)
                ),
            )

    # ==========================================================
    # MY LOCATION
    # ==========================================================

    def load_current_location(self):

        self._set_loading(
            True
        )

        thread = threading.Thread(
            target=self._fetch_my_location,
            daemon=True,
        )

        thread.start()

    def _fetch_my_location(self):

        try:

            location = (
                self.weather_api
                .get_current_location()
            )

            raw_weather = (
                self.weather_api
                .get_weather(
                    location["latitude"],
                    location["longitude"],
                    self.temperature_unit,
                )
            )

            weather = (
                parse_weather_data(
                    raw_weather,
                    location["city"],
                    location["country"],
                    location["latitude"],
                    location["longitude"],
                )
            )

            self.after(
                0,
                lambda:
                self._display_weather(
                    weather,
                    "Approximate IP location",
                ),
            )

        except Exception as error:

            self.after(
                0,
                lambda:
                self._handle_error(
                    (
                        "Could not determine "
                        "your approximate location.\n\n"
                        f"{error}"
                    )
                ),
            )

    # ==========================================================
    # DISPLAY
    # ==========================================================

    def _display_weather(
        self,
        weather,
        source,
    ):

        self.current_weather = weather

        self.current_city = (
            weather.city
        )

        self.current_country = (
            weather.country
        )

        self.current_latitude = (
            weather.latitude
        )

        self.current_longitude = (
            weather.longitude
        )

        # ======================================================
        # UV
        # ======================================================

        uv_index = 0

        if weather.daily:

            uv_index = (
                weather.daily[0]
                .uv_index
            )

        # ======================================================
        # VISIBILITY
        # ======================================================

        visibility_km = 0

        if weather.hourly:

            visibility_km = (
                weather.hourly[0]
                .visibility / 1000
            )

        # ======================================================
        # UPDATE CURRENT WEATHER
        # ======================================================

        self.weather_card.update_weather(
            weather,
            self.temperature_unit,
            uv_index,
            visibility_km,
        )

        # ======================================================
        # UPDATE FORECAST
        # ======================================================

        self.forecast_card.update_forecast(
            weather.hourly,
            weather.daily,
            self.temperature_unit,
        )

        # ======================================================
        # LOCATION INFO
        # ======================================================

        self.location_source_label.config(
            text=(
                f"Location source: {source}"
                f"   •   "
                f"Coordinates: "
                f"{weather.latitude:.5f}, "
                f"{weather.longitude:.5f}"
            )
        )

        self.timezone_label.config(
            text=(
                f"Timezone: "
                f"{weather.timezone}"
            )
        )

        # ======================================================
        # STATUS
        # ======================================================

        now = datetime.now().strftime(
            "%I:%M:%S %p"
        ).lstrip("0")

        self.status_label.config(
            text=(
                "✓ Weather loaded successfully"
            ),
            fg="#22c55e",
        )

        self.last_update_label.config(
            text=(
                f"Last refreshed: {now}"
            )
        )

        self._set_loading(
            False
        )

    # ==========================================================
    # REFRESH
    # ==========================================================

    def refresh_weather(self):

        if (
            self.current_latitude
            is None
        ):

            self.search_weather()

            return

        self._set_loading(
            True
        )

        thread = threading.Thread(
            target=self._refresh_coordinates,
            daemon=True,
        )

        thread.start()

    def _refresh_coordinates(self):

        try:

            raw_weather = (
                self.weather_api
                .get_weather(
                    self.current_latitude,
                    self.current_longitude,
                    self.temperature_unit,
                )
            )

            weather = (
                parse_weather_data(
                    raw_weather,
                    self.current_city,
                    self.current_country,
                    self.current_latitude,
                    self.current_longitude,
                )
            )

            self.after(
                0,
                lambda:
                self._display_weather(
                    weather,
                    "Manual refresh",
                ),
            )

        except Exception as error:

            self.after(
                0,
                lambda:
                self._handle_error(
                    str(error)
                ),
            )

    # ==========================================================
    # AUTO REFRESH
    # ==========================================================

    def auto_refresh(self):

        if (
            self.current_latitude
            is not None
        ):

            self.refresh_weather()

        self.after(
            AUTO_REFRESH_MS,
            self.auto_refresh,
        )

    # ==========================================================
    # TEMPERATURE UNIT
    # ==========================================================

    def toggle_temperature_unit(self):

        if (
            self.temperature_unit
            == "celsius"
        ):

            self.temperature_unit = (
                "fahrenheit"
            )

        else:

            self.temperature_unit = (
                "celsius"
            )

        self.refresh_weather()

    # ==========================================================
    # LOADING
    # ==========================================================

    def _set_loading(
        self,
        loading: bool,
    ):

        if loading:

            self.status_label.config(
                text=(
                    "⏳ Fetching latest "
                    "weather data..."
                ),
                fg="#38bdf8",
            )

            self.refresh_button.config(
                state="disabled"
            )

            self.location_button.config(
                state="disabled"
            )

        else:

            self.refresh_button.config(
                state="normal"
            )

            self.location_button.config(
                state="normal"
            )

    # ==========================================================
    # ERROR
    # ==========================================================

    def _handle_error(
        self,
        message,
    ):

        self._set_loading(
            False
        )

        self.status_label.config(
            text="✕ Unable to load weather",
            fg="#ef4444",
        )

        messagebox.showerror(
            "Weather Error",
            (
                "The weather request could "
                "not be completed.\n\n"
                f"{message}\n\n"
                "Please check your internet "
                "connection and location."
            ),
        )

    # ==========================================================
    # SCROLLING
    # ==========================================================

    def _update_scroll_region(
        self,
        event=None,
    ):

        self.main_canvas.configure(
            scrollregion=(
                self.main_canvas.bbox(
                    "all"
                )
            )
        )

    def _resize_main_frame(
        self,
        event,
    ):

        self.main_canvas.itemconfig(
            self.main_window,
            width=event.width,
        )

    # ==========================================================
    # OPEN-METEO
    # ==========================================================

    def _open_open_meteo(self):

        import webbrowser

        webbrowser.open(
            OPEN_METEO_WEBSITE
        )

    # ==========================================================
    # CLOSE
    # ==========================================================

    def _on_close(self):

        self.destroy()


def requests_error_types():

    import requests

    return (
        requests.exceptions.RequestException,
    )