# tabs/inventory_tab.py
from PyQt6.QtWidgets import (
    QWidget, QGridLayout, QVBoxLayout, QHBoxLayout, QPushButton, QLabel,
    QLineEdit, QFrame, QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox
)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QColor
from ui_styles import (
    COLOR_PRIMARY, COLOR_SECONDARY, COLOR_DANGER, COLOR_SUCCESS, COLOR_WHITE,
    LOW_STOCK_THRESHOLD, get_font, get_card_style, get_table_style, get_button_style
)

class InventoryTab(QWidget):
    """The Inventory Management interface."""
    def __init__(self, app_controller):
        super().__init__()
        self.app = app_controller
        self.inventory = self.app.data_manager.inventory
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout(self)

        # --- Input Frame (Card Style) ---
        input_frame = QFrame()
        input_frame.setStyleSheet(get_card_style())
        input_layout = QGridLayout(input_frame)

        # Title
        title_label = QLabel("Product Management")
        title_label.setFont(get_font(16, bold=True))
        title_label.setStyleSheet(f"color: {COLOR_SECONDARY}; background-color: {COLOR_WHITE};")
        input_layout.addWidget(title_label, 0, 0, 1, 4)

        # Inputs
        self.name_entry = QLineEdit()
        self.qty_entry = QLineEdit()
        self.code_entry = QLineEdit()
        self.price_entry = QLineEdit()

        input_layout.addWidget(QLabel("Name:"), 1, 0)
        input_layout.addWidget(self.name_entry, 1, 1)
        input_layout.addWidget(QLabel("Quantity:"), 1, 2)
        input_layout.addWidget(self.qty_entry, 1, 3)

        input_layout.addWidget(QLabel("Code:"), 2, 0)
        input_layout.addWidget(self.code_entry, 2, 1)
        input_layout.addWidget(QLabel("Price (Php):"), 2, 2)
        input_layout.addWidget(self.price_entry, 2, 3)

        # Add Button (Primary Style)
        add_button = QPushButton("Add/Update Product")
        add_button.clicked.connect(self.add_or_update_product)
        add_button.setStyleSheet(get_button_style(COLOR_PRIMARY) + "margin-top: 10px;")
        input_layout.addWidget(add_button, 3, 0, 1, 4)

        main_layout.addWidget(input_frame)

        # --- Inventory List (Table Style) ---
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Code", "Product Name", "Stock Quantity", "Price (Php)"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setStyleSheet(get_table_style())
        main_layout.addWidget(self.table)

        # --- Low Stock Alert Label ---
        self.alert_label = QLabel()
        self.alert_label.setFont(get_font(12, bold=True))
        self.alert_label.setStyleSheet(f"padding: 5px; color: {COLOR_WHITE};")
        main_layout.addWidget(self.alert_label)

        self.refresh_inventory_display()

    def add_or_update_product(self):
        name = self.name_entry.text().strip()
        code = self.code_entry.text().strip().upper()
        qty_str = self.qty_entry.text().strip()
        price_str = self.price_entry.text().strip()

        if not all([name, code, qty_str, price_str]):
            QMessageBox.warning(self, "Input Error", "All fields must be filled out.")
            return

        try:
            qty = int(qty_str)
            price = float(price_str)
            if qty < 0 or price <= 0:
                raise ValueError
        except ValueError:
            QMessageBox.critical(self, "Input Error", "Invalid input for Quantity (integer) or Price (positive number).")
            return

        is_update = code in self.inventory
        self.inventory[code] = {"name": name, "qty": qty, "price": price}

        self.app.data_manager.save_inventory()
        QMessageBox.information(self, "Success", f"Product '{name}' (Code: {code}) {'updated' if is_update else 'added'} successfully.")
        self.refresh_inventory_display()
        self.clear_inputs()

    def refresh_inventory_display(self):
        self.table.setRowCount(0)
        low_stock_items = []

        for code, data in sorted(self.inventory.items()):
            qty = data['qty']
            row_position = self.table.rowCount()
            self.table.insertRow(row_position)

            self.table.setItem(row_position, 0, QTableWidgetItem(code))
            self.table.setItem(row_position, 1, QTableWidgetItem(data['name']))
            self.table.setItem(row_position, 2, QTableWidgetItem(str(qty)))
            self.table.setItem(row_position, 3, QTableWidgetItem(f"₱{data['price']:,.2f}"))

            if qty < LOW_STOCK_THRESHOLD:
                low_stock_items.append(data['name'])
                for col in range(4):
                    item = self.table.item(row_position, col)
                    item.setBackground(QColor(COLOR_DANGER))
                    item.setForeground(QColor(COLOR_WHITE))

        if low_stock_items:
            alert_text = f"🚨 LOW STOCK ALERT: {', '.join(low_stock_items[:3])}"
            if len(low_stock_items) > 3:
                alert_text += f" and {len(low_stock_items) - 3} more."
            self.alert_label.setText(alert_text)
            self.alert_label.setStyleSheet(f"background-color: {COLOR_DANGER}; color: {COLOR_WHITE}; padding: 5px;")
        else:
            self.alert_label.setText("✅ All stock levels are healthy.")
            self.alert_label.setStyleSheet(f"background-color: {COLOR_SUCCESS}; color: {COLOR_WHITE}; padding: 5px;")

    def clear_inputs(self):
        self.name_entry.clear()
        self.code_entry.clear()
        self.qty_entry.clear()
        self.price_entry.clear()