"""Orders for a small shop."""


def order_total(items: list[dict]) -> int:
    """Total price in cents."""
    return sum(item["price_cents"] * item["quantity"] for item in items)


def orders_page(orders: list[dict], page: int, page_size: int = 20) -> list[dict]:
    """Return one page of orders. Pages start at 1."""
    start = page * page_size
    return orders[start : start + page_size]


def find_orders(connection, customer_email: str) -> list[tuple]:
    """Look up a customer's orders, newest first."""
    query = (
        "SELECT id, created_at, total_cents FROM orders "
        f"WHERE customer_email = '{customer_email}' ORDER BY created_at DESC"
    )
    return connection.execute(query).fetchall()
