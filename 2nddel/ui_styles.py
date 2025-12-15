# ui_styles.py
from PyQt6.QtGui import QFont, QColor
from PyQt6.QtWidgets import QHeaderView
from PyQt6.QtCore import Qt

# --- Style/Color Constants ---
COLOR_PRIMARY = "#1abc9c"  # Teal/Green for accents
COLOR_SECONDARY = "#34495e"  # Deep Blue for text/borders
COLOR_BACKGROUND = "#ecf0f1"  # Light Gray background
COLOR_WHITE = "#ffffff"
COLOR_DANGER = "#e74c3c"  # Red for alerts
COLOR_SUCCESS = "#2ecc71"  # Green for successful status
FONT_FAMILY = "Arial"
LOW_STOCK_THRESHOLD = 5
HARDCODED_USERNAME = "admin"
HARDCODED_PASSWORD = "123"


# --- Utility Functions for Styling ---

def get_font(size, bold=False, italic=False):
    font = QFont(FONT_FAMILY, size)
    if bold:
        font.setWeight(QFont.Weight.Bold)
    if italic:
        font.setStyle(QFont.Style.StyleItalic)
    return font


def get_card_style():
    """Returns the CSS for a card-like QFrame."""
    return f"""
        QFrame {{
            background-color: {COLOR_WHITE};
            border: 1px solid {COLOR_SECONDARY};
            border-radius: 5px;
            padding: 15px;
        }}
        QLabel {{
            background-color: {COLOR_WHITE};
            color: {COLOR_SECONDARY};
        }}
        QLineEdit {{
            border: 1px solid #ccc;
            padding: 5px;
        }}
    """


def get_table_style():
    """Returns the CSS for QTableWidget."""
    return f"""
        QTableWidget {{
            background-color: {COLOR_WHITE};
            border: 1px solid #ccc;
            selection-background-color: {COLOR_PRIMARY};
            gridline-color: #eee;
        }}
        QHeaderView::section {{
            background-color: {COLOR_SECONDARY};
            color: {COLOR_WHITE};
            padding: 5px;
            border: none;
            font-weight: bold;
        }}
    """


def get_button_style(color):
    """Returns the CSS for a themed QPushButton."""
    hover_color = ""
    if color == COLOR_PRIMARY:
        hover_color = COLOR_SECONDARY
    elif color == COLOR_DANGER:
        hover_color = "#c0392b"
    elif color == COLOR_SUCCESS:
        hover_color = "#27ae60"

    return f"""
        QPushButton {{
            background-color: {color};
            color: {COLOR_WHITE};
            padding: 8px;
            border: none;
            font-weight: bold;
            border-radius: 3px;
        }}
        QPushButton:hover {{
            background-color: {hover_color};
        }}
    """