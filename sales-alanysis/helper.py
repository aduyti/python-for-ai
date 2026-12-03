def calculate_total(quantity, price):
    """
    Calculate the total price for a given quantity and price.

    Parameters:
    quantity (float): The quantity of items.
    price (float): The price per item.

    Returns:
    float: The total price.
    """
    return quantity * price


def format_currency(value):
    """
    Format a numeric value as currency.

    Parameters:
    value (float): The numeric value to format.

    Returns:
    str: The formatted currency string.
    """
    return f"${(value):,.2f}"


# This keeps running even if file doesn't exist
try:
    with open("data.txt", "r") as f:
        content = f.read()
except FileNotFoundError:
    print("Could not find data.txt")
    content = "default data"
print("Done!")  # Always reaches here
