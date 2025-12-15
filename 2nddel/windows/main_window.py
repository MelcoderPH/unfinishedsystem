# windows/main_window.py
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QTabWidget, QFrame
)
from PyQt6.QtCore import QSize
from ui_styles import (
    COLOR_BACKGROUND, COLOR_SECONDARY, COLOR_PRIMARY, COLOR_DANGER,
    get_font, get_button_style
)
from tabs.inventory_tab import InventoryTab
from tabs.sales_tab import SalesTab
from tabs.service_tab import ServiceTab


class MainWindow(QMainWindow):
    """The main application frame containing all tabs."""

    def __init__(self, app_controller):
        super().__init__()
        self.app_controller = app_controller
        self.setWindowTitle("MEL Computer Parts and Services Management")
        self.setGeometry(100, 100, 1100, 750)
        self.setStyleSheet(f"QMainWindow, QWidget {{ background-color: {COLOR_BACKGROUND}; }}")

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Header Frame
        header_frame = QFrame()
        header_frame.setStyleSheet(f"background-color: {COLOR_BACKGROUND};")
        header_layout = QHBoxLayout(header_frame)

        title_label = QLabel("MEL Computer Parts and Services Management")
        title_label.setFont(get_font(18, bold=True))
        title_label.setStyleSheet(f"color: {COLOR_SECONDARY}; background: transparent;")

        logout_button = QPushButton("Logout")
        logout_button.clicked.connect(self.app_controller.show_login_window)
        logout_button.setFixedSize(QSize(80, 30))
        logout_button.setStyleSheet(get_button_style(COLOR_DANGER) + "padding: 5px;")

        header_layout.addWidget(title_label)
        header_layout.addStretch(1)
        header_layout.addWidget(logout_button)
        main_layout.addWidget(header_frame)

        # Tab Widget
        self.tabs = QTabWidget()
        self.tabs.setFont(get_font(11, bold=True))
        self.tabs.setStyleSheet(f"""
            QTabWidget::pane {{ border: 0; }}
            QTabBar::tab {{
                background: {COLOR_SECONDARY};
                color: white;
                padding: 10px 15px;
                border-top-left-radius: 5px;
                border-top-right-radius: 5px;
            }}
            QTabBar::tab:selected {{
                background: {COLOR_PRIMARY};
                margin-bottom: -1px;
            }}
            QTabBar::tab:hover {{ background: {COLOR_PRIMARY}; }}
        """)
        main_layout.addWidget(self.tabs)

        # Create and add tabs (instantiated here)
        self.inventory_tab = InventoryTab(self.app_controller)
        self.service_tab = ServiceTab(self.app_controller)
        self.sales_tab = SalesTab(self.app_controller)

        self.tabs.addTab(self.inventory_tab, "📦 Product Inventory")
        self.tabs.addTab(self.service_tab, "🛠️ Service Requests")
        self.tabs.addTab(self.sales_tab, "💰 Sales Transaction")

        self.tabs.currentChanged.connect(self.on_tab_change)

    def on_tab_change(self, index):
        current_widget = self.tabs.widget(index)
        if isinstance(current_widget, InventoryTab):
            current_widget.refresh_inventory_display()
        elif isinstance(current_widget, ServiceTab):
            current_widget.refresh_display()
        elif isinstance(current_widget, SalesTab):
            current_widget.clear_cart()

    def refresh_inventory_tab(self):
        """Forces a refresh on the inventory tab from the main window."""
        self.inventory_tab.refresh_inventory_display()