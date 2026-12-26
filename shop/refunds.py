"""Refunds for paid orders. Amounts are whole cents."""


def refund_order(db, gateway, order_id, items):
    """Refund some items of an order. `items` maps an item id to a quantity."""
    order = db.get_order(order_id)
    if order is None:
        raise LookupError(order_id)
    already_refunded = db.refunded_cents(order_id)
    remaining = order.paid_cents - already_refunded

    amount = 0
    for item_id, quantity in items.items():
        line = order.lines[item_id]
        if quantity > line.quantity:
            raise ValueError("more items than were ordered")
        amount += line.price_cents * quantity

    if amount <= 0:
        raise ValueError("nothing to refund")

    note = f"Refund for order {order_id}"
    if amount > order.paid_cents:
        raise ValueError("refund is larger than what is left")
    gateway.refund(order.payment_id, amount, note)
    db.add_refund(order_id, amount)
    return amount
