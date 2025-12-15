# windows/login_window.py
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QLineEdit,
    QMessageBox, QFrame
)
from PyQt6.QtCore import Qt
from ui_styles import (
    COLOR_BACKGROUND, COLOR_WHITE, COLOR_SECONDARY, COLOR_PRIMARY,
    HARDCODED_USERNAME, HARDCODED_PASSWORD, get_font
)


class LoginWindow(QWidget):
    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.setWindowTitle("MEL POS Login")
        self.setGeometry(100, 100, 600, 500)

        # Set a simple light gray background for the whole window
        self.setStyleSheet("background-color: #f0f2f5;")

        # Main Layout to center the box
        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # --- The Login Box (Simple Card) ---
        card = QFrame()
        card.setFixedSize(350, 420)
        # Simple white box with a thin gray border and slight rounding
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border: 1px solid #dcdcdc;
                border-radius: 8px;
            }}
        """)

        # Layout inside the card
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(15)
        card_layout.setContentsMargins(30, 30, 30, 30)

        # 1. Header
        title = QLabel("Login")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(f"color: {COLOR_SECONDARY}; font-size: 22px; font-weight: bold; border: none;")
        card_layout.addWidget(title)

        subtitle = QLabel("Enter your credentials below")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #666; font-size: 12px; margin-bottom: 10px; border: none;")
        card_layout.addWidget(subtitle)

        # 2. Inputs
        # Username
        card_layout.addWidget(QLabel("Username:", styleSheet="color: #333; font-weight: bold; border: none;"))
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("admin")
        self.username_input.setFixedHeight(35)
        self.username_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ccc;
                border-radius: 4px;
                padding: 5px;
                background-color: white;
                color: #333;
            }
        """)
        card_layout.addWidget(self.username_input)

        # Password
        card_layout.addWidget(QLabel("Password:", styleSheet="color: #333; font-weight: bold; border: none;"))
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("123")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setFixedHeight(35)
        self.password_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ccc;
                border-radius: 4px;
                padding: 5px;
                background-color: white;
                color: #333;
            }
        """)
        self.password_input.returnPressed.connect(self.attempt_login)
        card_layout.addWidget(self.password_input)

        # 3. Button
        login_btn = QPushButton("Log In")
        login_btn.setFixedHeight(40)
        login_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        login_btn.clicked.connect(self.attempt_login)
        # Standard colored button
        login_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLOR_PRIMARY};
                color: white;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: #16a085;
            }}
        """)
        card_layout.addWidget(login_btn)

        # Demo Text
        demo_text = QLabel(f"Demo: {HARDCODED_USERNAME} / {HARDCODED_PASSWORD}")
        demo_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        demo_text.setStyleSheet("color: #888; font-size: 11px; border: none;")
        card_layout.addWidget(demo_text)

        # Add card to main layout
        main_layout.addWidget(card)

    def attempt_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()

        if username == HARDCODED_USERNAME and password == HARDCODED_PASSWORD:
            self.main_app.show_main_window()
        else:
            QMessageBox.warning(self, "Login Failed", "Invalid username or password.")
            self.password_input.clear()