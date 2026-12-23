"""Orders for a small shop."""


def order_total(items: list[dict]) -> int:
    """Total price in cents."""
    return sum(item["price_cents"] * item["quantity"] for item in items)
