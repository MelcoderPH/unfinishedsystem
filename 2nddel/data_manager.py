# data_manager.py
import json
import os
from PyQt6.QtWidgets import QMessageBox

INVENTORY_DATA_FILE = "pos_inventory_data.json"
SERVICE_DATA_FILE = "pos_service_data.json"

class DataManager:
    """Handles all data loading and saving operations."""
    def __init__(self):
        self.inventory = self._load_data(INVENTORY_DATA_FILE, {})
        self.service_requests = self._load_data(SERVICE_DATA_FILE, default_data={
            "1001": {"id": "1001", "customer": "Renz Arriola", "device": "Laptop Diagnostics",
                     "description": "Overheating issues", "status": "Pending", "date": "2023-11-20 09:30:00"},
        })

    def _load_data(self, file_path, default_data={}):
        """Loads data from a JSON file."""
        if os.path.exists(file_path):
            try:
                with open(file_path, 'r') as f:
                    return json.load(f)
            except Exception:
                return default_data
        return default_data

    def save_inventory(self):
        """Saves inventory data."""
        self._save_data(INVENTORY_DATA_FILE, self.inventory)

    def save_service_requests(self):
        """Saves service request data."""
        self._save_data(SERVICE_DATA_FILE, self.service_requests)

    def _save_data(self, file_path, data):
        """Saves data to a JSON file."""
        try:
            with open(file_path, 'w') as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            # Note: We pass None as parent here since DataManager might be instantiated early
            QMessageBox.critical(None, "Save Error", f"Could not save data: {e}")