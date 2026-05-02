"""
GUI controller for the Inventory Tracker using Qt Designer.
"""

import os
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget, QMessageBox

from inventory_manager import validate_item, format_item
from file_handler import save_item_to_csv


class InventoryTrackerApp(QWidget):
    """Main window for the Inventory Tracker application."""

    def __init__(self) -> None:
        """Loads the Qt Designer UI file and connects button actions."""
        super().__init__()

        ui_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inventory_tracker.ui")
        uic.loadUi(ui_path, self)

        self.setWindowTitle("Inventory Tracker")

        self.add_button.clicked.connect(self.add_item)
        self.remove_button.clicked.connect(self.remove_item)
        self.clear_button.clicked.connect(self.clear_input)

    def add_item(self) -> None:
        """Adds an item to the inventory list and saves it to CSV."""
        item_name = self.item_name_input.text().strip()
        quantity_text = self.quantity_input.text().strip()
        category = self.category_input.currentText()

        is_valid, error_message = validate_item(item_name, quantity_text, category)

        if not is_valid:
            QMessageBox.warning(self, "Input Error", error_message)
            self.status_label.setText(f"Error: {error_message}")
            self.status_label.setStyleSheet("color: red; font-weight: bold;")
            return

        quantity = int(quantity_text)

        try:
            save_item_to_csv(item_name, quantity, category)
        except Exception:
            QMessageBox.critical(self, "Save Error", "Could not save item.")
            self.status_label.setText("Error: Could not save item.")
            self.status_label.setStyleSheet("color: red; font-weight: bold;")
            return

        formatted_item = format_item(item_name, quantity, category)
        self.inventory_list.addItem(formatted_item)

        self.status_label.setText("Item added and saved successfully.")
        self.status_label.setStyleSheet("color: green; font-weight: bold;")
        self.clear_input()

    def remove_item(self) -> None:
        """Removes the selected item from the inventory list."""
        selected_row = self.inventory_list.currentRow()

        if selected_row == -1:
            QMessageBox.warning(self, "Selection Error", "Please select an item to remove.")
            self.status_label.setText("Error: No item selected.")
            self.status_label.setStyleSheet("color: red; font-weight: bold;")
            return

        self.inventory_list.takeItem(selected_row)
        self.status_label.setText("Selected item removed.")
        self.status_label.setStyleSheet("color: green; font-weight: bold;")

    def clear_input(self) -> None:
        """Clears the input fields."""
        self.item_name_input.clear()
        self.quantity_input.clear()
        self.category_input.setCurrentIndex(0)