# main.py
import sys
from PyQt6.QtWidgets import QApplication
# Import necessary components from the other modules
from data_manager import DataManager
from windows.login_window import LoginWindow
from windows.main_window import MainWindow


class POSAppController:
    """
    Manages the application state and window switching (Login <-> Main App).
    This class connects all the different modules.
    """

    def __init__(self, qt_app):
        self.qt_app = qt_app
        # 1. Initialize DataManager, making the data accessible to all parts of the application
        self.data_manager = DataManager()
        self.login_window = None
        self.main_window = None

        # Start the application at the login screen
        self.show_login_window()

    def show_login_window(self):
        """Switches to the login screen."""
        # Close the main window if it's open
        if self.main_window:
            self.main_window.close()
            self.main_window = None

        # Create and show the LoginWindow
        if not self.login_window:
            self.login_window = LoginWindow(
                self)  # Pass self (the controller) for access to methods like show_main_window

        self.login_window.show()

    def show_main_window(self):
        """Switches to the main application."""
        # Close the login window
        if self.login_window:
            self.login_window.close()
            self.login_window = None

        # Create and show the MainWindow
        if not self.main_window:
            self.main_window = MainWindow(self)  # Pass self (the controller) for access to data and other methods

        self.main_window.show()


# --- Application Entry Point ---
if __name__ == '__main__':
    # 1. Create the application instance
    app = QApplication(sys.argv)

    # Use Fusion style for a clean base appearance
    app.setStyle("Fusion")

    # 2. Instantiate the controller (this starts the entire application flow)
    controller = POSAppController(app)

    # 3. Start the Qt event loop
    sys.exit(app.exec())