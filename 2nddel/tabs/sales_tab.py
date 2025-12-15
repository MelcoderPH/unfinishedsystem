# tabs/sales_tab.py
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QLineEdit, QFrame,
    QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox, QSizePolicy
)
from PyQt6.QtCore import Qt
from ui_styles import (
    COLOR_PRIMARY, COLOR_SECONDARY, COLOR_DANGER, COLOR_SUCCESS, COLOR_WHITE,
    get_font, get_card_style, get_table_style, get_button_style
)


class SalesTab(QWidget):
    """The Sales Transaction interface (Point of Sale)."""

    def __init__(self, app_controller):
        super().__init__()
        self.app = app_controller
        self.inventory = self.app.data_manager.inventory
        self.cart = {}
        self.init_ui()

    def init_ui(self):
        main_layout = QHBoxLayout(self)

        # Left Frame: Input (Card Style)
        left_frame = QFrame()
        left_frame.setStyleSheet(get_card_style())
        left_layout = QVBoxLayout(left_frame)
        left_frame.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)

        title_label = QLabel("Add Item to Cart")
        title_label.setFont(get_font(14, bold=True))
        left_layout.addWidget(title_label)

        left_layout.addWidget(QLabel("Product Code:"))
        self.code_entry = QLineEdit()
        self.code_entry.returnPressed.connect(self.add_to_cart)
        left_layout.addWidget(self.code_entry)

        left_layout.addWidget(QLabel("Quantity:"))
        self.qty_entry = QLineEdit()
        self.qty_entry.setText("1")
        self.qty_entry.returnPressed.connect(self.add_to_cart)
        left_layout.addWidget(self.qty_entry)

        # Add Button (Primary Style)
        add_button = QPushButton("➕ Add to Cart")
        add_button.clicked.connect(self.add_to_cart)
        add_button.setStyleSheet(get_button_style(COLOR_PRIMARY) + "padding: 10px;")
        left_layout.addWidget(add_button)

        left_layout.addStretch(1)
        main_layout.addWidget(left_frame, 1)

        # Right Frame: Cart & Total (Card Style)
        right_frame = QFrame()
        right_frame.setStyleSheet(get_card_style())
        right_layout = QVBoxLayout(right_frame)

        title_label = QLabel("Current Cart")
        title_label.setFont(get_font(14, bold=True))
        right_layout.addWidget(title_label)

        # Cart Table
        self.cart_table = QTableWidget()
        self.cart_table.setColumnCount(4)
        self.cart_table.setHorizontalHeaderLabels(["Code", "Product", "Qty", "Subtotal"])
        self.cart_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        self.cart_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.cart_table.setStyleSheet(get_table_style())
        right_layout.addWidget(self.cart_table)

        # Total Display
        total_frame = QFrame()
        total_frame.setStyleSheet(f"background-color: {COLOR_WHITE}; border: none;")
        total_layout = QHBoxLayout(total_frame)
        total_layout.addWidget(QLabel("GRAND TOTAL:", font=get_font(16, bold=True)))
        self.total_label = QLabel("₱0.00", font=get_font(16, bold=True))
        self.total_label.setStyleSheet(f"color: {COLOR_DANGER};")
        total_layout.addStretch(1)
        total_layout.addWidget(self.total_label)
        right_layout.addWidget(total_frame)

        # Finalize Sale Button (Success Style)
        finalize_button = QPushButton("✅ FINALIZE SALE & DEDUCT STOCK")
        finalize_button.clicked.connect(self.finalize_sale)
        finalize_button.setStyleSheet(get_button_style(COLOR_SUCCESS) + "padding: 12px;")
        right_layout.addWidget(finalize_button)

        # Clear Cart Button (Danger Style)
        clear_button = QPushButton("🗑️ Clear Cart")
        clear_button.clicked.connect(self.clear_cart)
        clear_button.setStyleSheet(get_button_style(COLOR_DANGER) + "padding: 8px;")
        right_layout.addWidget(clear_button)

        main_layout.addWidget(right_frame, 2)

    def add_to_cart(self):
        code = self.code_entry.text().strip().upper()
        qty_str = self.qty_entry.text().strip()

        try:
            qty = int(qty_str)
            if qty <= 0: raise ValueError
        except ValueError:
            QMessageBox.warning(self, "Input Error", "Invalid quantity.")
            return

        if code not in self.inventory:
            QMessageBox.critical(self, "Stock Error", f"Product code '{code}' not found.")
            return

        product = self.inventory[code]
        current_inventory_qty = product['qty']
        current_cart_qty = self.cart.get(code, {'qty': 0})['qty']

        if (current_cart_qty + qty) > current_inventory_qty:
            QMessageBox.critical(self, "Stock Error",
                                 f"Adding {qty} would exceed available stock ({current_inventory_qty}).")
            return

        if code in self.cart:
            self.cart[code]['qty'] += qty
        else:
            self.cart[code] = {
                'name': product['name'],
                'price': product['price'],
                'qty': qty
            }

        self.code_entry.clear()
        self.qty_entry.setText("1")
        self.refresh_cart_display()

    def refresh_cart_display(self):
        self.cart_table.setRowCount(0)
        total = 0.0

        for code, data in self.cart.items():
            subtotal = data['price'] * data['qty']
            total += subtotal
            row_position = self.cart_table.rowCount()
            self.cart_table.insertRow(row_position)

            self.cart_table.setItem(row_position, 0, QTableWidgetItem(code))
            self.cart_table.setItem(row_position, 1, QTableWidgetItem(data['name']))
            self.cart_table.setItem(row_position, 2, QTableWidgetItem(str(data['qty'])))
            self.cart_table.setItem(row_position, 3, QTableWidgetItem(f"₱{subtotal:,.2f}"))

            # Align right for currency
            self.cart_table.item(row_position, 3).setTextAlignment(
                Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            self.cart_table.item(row_position, 2).setTextAlignment(Qt.AlignmentFlag.AlignCenter)

        self.total_label.setText(f"₱{total:,.2f}")

    def finalize_sale(self):
        if not self.cart:
            QMessageBox.warning(self, "Sale Error", "The cart is empty. Nothing to sell.")
            return

        total_amount = sum(item['price'] * item['qty'] for item in self.cart.values())

        reply = QMessageBox.question(self, 'Confirm Sale',
                                     f"Confirm sale for a total of ₱{total_amount:,.2f}?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                                     QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            for code, data in self.cart.items():
                self.inventory[code]['qty'] -= data['qty']

            self.app.data_manager.save_inventory()

            QMessageBox.information(self, "Sale Complete",
                                    f"Transaction finalized! Total: ₱{total_amount:,.2f}. Inventory updated and stock deducted.")
            self.clear_cart()

            if self.app.main_window:
                self.app.main_window.refresh_inventory_tab()
        else:
            QMessageBox.information(self, "Sale Canceled", "Transaction aborted.")

    def clear_cart(self):
        self.cart = {}
        self.refresh_cart_display()