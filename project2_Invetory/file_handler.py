"""
Handles saving inventory data to CSV.
"""

import csv
import os


def save_item_to_csv(item_name: str, quantity: int, category: str) -> None:
    """Saves an inventory item to inventory.csv inside the project folder."""
    file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inventory.csv")

    file_exists = os.path.isfile(file_path)

    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Item Name", "Quantity", "Category"])

        writer.writerow([item_name, quantity, category])