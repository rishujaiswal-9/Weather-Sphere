import tkinter as tk
from tkinter import ttk


BG = "#0b1220"
SURFACE = "#111b2e"
SURFACE_2 = "#17243a"
CARD = "#18263d"
CARD_HOVER = "#20314d"

PRIMARY = "#38bdf8"
PRIMARY_DARK = "#0284c7"

TEXT = "#f8fafc"
TEXT_SECONDARY = "#a8b5c7"
TEXT_MUTED = "#718096"

SUCCESS = "#22c55e"
WARNING = "#f59e0b"
DANGER = "#ef4444"

BORDER = "#263751"


def configure_styles(
    root: tk.Tk,
):

    style = ttk.Style(root)

    try:
        style.theme_use(
            "clam"
        )
    except tk.TclError:
        pass

    style.configure(
        "App.TFrame",
        background=BG,
    )

    style.configure(
        "Card.TFrame",
        background=CARD,
    )

    style.configure(
        "Surface.TFrame",
        background=SURFACE,
    )

    style.configure(
        "Title.TLabel",
        background=BG,
        foreground=TEXT,
        font=(
            "Segoe UI",
            27,
            "bold",
        ),
    )

    style.configure(
        "Subtitle.TLabel",
        background=BG,
        foreground=TEXT_SECONDARY,
        font=(
            "Segoe UI",
            10,
        ),
    )

    style.configure(
        "Location.TLabel",
        background=CARD,
        foreground=TEXT,
        font=(
            "Segoe UI",
            19,
            "bold",
        ),
    )

    style.configure(
        "Small.TLabel",
        background=CARD,
        foreground=TEXT_SECONDARY,
        font=(
            "Segoe UI",
            9,
        ),
    )

    style.configure(
        "Temperature.TLabel",
        background=CARD,
        foreground=TEXT,
        font=(
            "Segoe UI",
            52,
            "bold",
        ),
    )

    style.configure(
        "Condition.TLabel",
        background=CARD,
        foreground=TEXT_SECONDARY,
        font=(
            "Segoe UI",
            13,
        ),
    )

    style.configure(
        "MetricTitle.TLabel",
        background=CARD,
        foreground=TEXT_MUTED,
        font=(
            "Segoe UI",
            9,
        ),
    )

    style.configure(
        "MetricValue.TLabel",
        background=CARD,
        foreground=TEXT,
        font=(
            "Segoe UI",
            11,
            "bold",
        ),
    )

    style.configure(
        "Section.TLabel",
        background=BG,
        foreground=TEXT,
        font=(
            "Segoe UI",
            15,
            "bold",
        ),
    )

    style.configure(
        "Forecast.TFrame",
        background=CARD,
    )

    style.configure(
        "ForecastLabel.TLabel",
        background=CARD,
        foreground=TEXT,
        font=(
            "Segoe UI",
            9,
        ),
    )

    style.configure(
        "ForecastTemp.TLabel",
        background=CARD,
        foreground=TEXT,
        font=(
            "Segoe UI",
            10,
            "bold",
        ),
    )

    style.configure(
        "Search.TEntry",
        fieldbackground=SURFACE_2,
        foreground=TEXT,
        insertcolor=TEXT,
        bordercolor=BORDER,
        lightcolor=BORDER,
        darkcolor=BORDER,
        padding=12,
        font=(
            "Segoe UI",
            11,
        ),
    )

    style.configure(
        "Primary.TButton",
        background=PRIMARY_DARK,
        foreground="white",
        borderwidth=0,
        padding=(
            15,
            10,
        ),
        font=(
            "Segoe UI",
            10,
            "bold",
        ),
    )

    style.map(
        "Primary.TButton",
        background=[
            (
                "active",
                PRIMARY,
            )
        ],
    )

    style.configure(
        "Secondary.TButton",
        background=SURFACE_2,
        foreground=TEXT,
        borderwidth=0,
        padding=(
            12,
            9,
        ),
        font=(
            "Segoe UI",
            9,
            "bold",
        ),
    )

    style.map(
        "Secondary.TButton",
        background=[
            (
                "active",
                CARD_HOVER,
            )
        ],
    )

    style.configure(
        "TScrollbar",
        background=SURFACE_2,
        troughcolor=BG,
        bordercolor=BG,
        arrowcolor=TEXT_SECONDARY,
    )