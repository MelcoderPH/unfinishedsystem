# tabs/service_tab.py
import time
from PyQt6.QtWidgets import (
    QWidget, QGridLayout, QVBoxLayout, QHBoxLayout, QPushButton, QLabel,
    QLineEdit, QFrame, QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from ui_styles import (
    COLOR_PRIMARY, COLOR_SECONDARY, COLOR_DANGER, COLOR_SUCCESS, COLOR_WHITE,
    COLOR_BACKGROUND,
    get_font, get_card_style, get_table_style, get_button_style
)

class ServiceTab(QWidget):
    """The Service Request tracking interface."""

    def __init__(self, app_controller):
        super().__init__()
        self.app = app_controller
        self.requests = self.app.data_manager.service_requests
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout(self)

        # --- Input Frame (Card Style) ---
        input_frame = QFrame()
        input_frame.setStyleSheet(get_card_style())
        input_layout = QGridLayout(input_frame)

        title_label = QLabel("Service Request Tracker")
        title_label.setFont(get_font(16, bold=True))
        title_label.setStyleSheet(f"color: {COLOR_SECONDARY}; background-color: {COLOR_WHITE};")
        input_layout.addWidget(title_label, 0, 0, 1, 4)

        # Inputs
        self.customer_entry = QLineEdit()
        self.device_entry = QLineEdit()
        self.desc_entry = QLineEdit()

        input_layout.addWidget(QLabel("Customer:"), 1, 0)
        input_layout.addWidget(self.customer_entry, 1, 1)

        input_layout.addWidget(QLabel("Device/Service:"), 1, 2)
        input_layout.addWidget(self.device_entry, 1, 3)

        input_layout.addWidget(QLabel("Description:"), 2, 0)
        input_layout.addWidget(self.desc_entry, 2, 1, 1, 3)

        # Button (Primary Style)
        add_button = QPushButton("Log New Request")
        add_button.clicked.connect(self.log_new_request)
        add_button.setStyleSheet(get_button_style(COLOR_PRIMARY) + "margin-top: 10px;")
        input_layout.addWidget(add_button, 3, 0, 1, 4)

        main_layout.addWidget(input_frame)

        # --- Request List (Table Style) ---
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Customer Name", "Device/Service", "Status", "Date Logged"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setStyleSheet(get_table_style())
        main_layout.addWidget(self.table)

        # --- Action Buttons ---
        action_frame = QFrame()
        action_frame.setStyleSheet(f"background-color: {COLOR_BACKGROUND}; border: none;")
        action_layout = QHBoxLayout(action_frame)
        self.id_entry = QLineEdit()
        self.id_entry.setPlaceholderText("Enter Request ID to change status")

        complete_button = QPushButton("Mark Completed")
        complete_button.clicked.connect(lambda: self.update_status('Completed'))
        complete_button.setStyleSheet(get_button_style(COLOR_SUCCESS))

        pending_button = QPushButton("Mark Pending")
        pending_button.clicked.connect(lambda: self.update_status('Pending'))
        pending_button.setStyleSheet(get_button_style("#e67e22"))  # Orange

        action_layout.addWidget(QLabel("Update Status:"))
        action_layout.addWidget(self.id_entry)
        action_layout.addWidget(complete_button)
        action_layout.addWidget(pending_button)
        main_layout.addWidget(action_frame)

        self.refresh_display()

    def log_new_request(self):
        customer = self.customer_entry.text().strip()
        device = self.device_entry.text().strip()
        description = self.desc_entry.text().strip()

        if not all([customer, device, description]):
            QMessageBox.warning(self, "Input Error", "All details must be filled out.")
            return

        request_id = str(int(time.time()))

        new_request = {
            "id": request_id,
            "customer": customer,
            "device": device,
            "description": description,
            "status": "Pending",
            "date": time.strftime('%Y-%m-%d %H:%M:%S')
        }

        self.requests[request_id] = new_request
        self.app.data_manager.save_service_requests()
        QMessageBox.information(self, "Success", f"Service Request {request_id} logged for {customer}.")
        self.clear_inputs()
        self.refresh_display()

    def update_status(self, new_status):
        request_id = self.id_entry.text().strip()
        if not request_id or request_id not in self.requests:
            QMessageBox.warning(self, "Selection Error", "Please enter a valid Request ID.")
            return

        self.requests[request_id]['status'] = new_status
        self.app.data_manager.save_service_requests()
        QMessageBox.information(self, "Update", f"Request {request_id} status updated to {new_status}.")
        self.id_entry.clear()
        self.refresh_display()

    def refresh_display(self):
        self.table.setRowCount(0)

        sorted_requests = sorted(self.requests.items(), key=lambda item: item[1]['date'], reverse=True)

        for req_id, req_data in sorted_requests:
            row_position = self.table.rowCount()
            self.table.insertRow(row_position)

            self.table.setItem(row_position, 0, QTableWidgetItem(req_data['id']))
            self.table.setItem(row_position, 1, QTableWidgetItem(req_data['customer']))
            self.table.setItem(row_position, 2, QTableWidgetItem(req_data['device']))
            self.table.setItem(row_position, 3, QTableWidgetItem(req_data['status']))
            self.table.setItem(row_position, 4, QTableWidgetItem(req_data['date']))

            status = req_data['status']
            if status == 'Completed':
                color = QColor(COLOR_SUCCESS).darker(150)  # Darker green for text
                bg_color = QColor("#e6fff5")  # Light green
            else:  # Pending
                color = QColor("#e67e22").darker(120)  # Darker orange for text
                bg_color = QColor("#fff5e6")  # Light orange

            for col in range(5):
                item = self.table.item(row_position, col)
                item.setForeground(color)
                item.setBackground(bg_color)

    def clear_inputs(self):
        self.customer_entry.clear()
        self.device_entry.clear()
        self.desc_entry.clear()