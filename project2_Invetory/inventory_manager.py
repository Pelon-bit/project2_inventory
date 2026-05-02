"""
Handles inventory validation and formatting.
"""


def validate_item(item_name: str, quantity_text: str, category: str) -> tuple[bool, str]:
    """Validates inventory item input."""
    if item_name.strip() == "":
        return False, "Item name cannot be empty."

    if quantity_text.strip() == "":
        return False, "Quantity cannot be empty."

    try:
        quantity = int(quantity_text)
    except ValueError:
        return False, "Quantity must be a whole number."

    if quantity < 0:
        return False, "Quantity cannot be negative."

    if category.strip() == "":
        return False, "Category must be selected."

    return True, ""


def format_item(item_name: str, quantity: int, category: str) -> str:
    """Formats an inventory item for display."""
    return f"{item_name} | Quantity: {quantity} | Category: {category}"