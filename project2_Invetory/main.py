"""
Main file for the Inventory Tracker application.
"""

import sys
from PyQt6.QtWidgets import QApplication
from gui import InventoryTrackerApp


def main() -> None:
    """Starts the Inventory Tracker application."""
    app = QApplication(sys.argv)
    window = InventoryTrackerApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()