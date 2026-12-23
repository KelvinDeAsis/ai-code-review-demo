"""Discount coupons. Amounts are whole cents."""

import sqlite3

SORTS = {"newest": "created_at DESC", "code": "code ASC"}


def list_coupons(db: sqlite3.Connection, codes: list[str], sort: str = "newest") -> list[tuple]:
    """The coupons with these codes, in the chosen order."""
    if sort not in SORTS:
        raise ValueError(f"unknown sort: {sort}")
    if not codes:
        return []
    marks = ", ".join("?" * len(codes))
    query = f"SELECT code, percent, used FROM coupons WHERE code IN ({marks}) ORDER BY {SORTS[sort]}"
    return db.execute(query, codes).fetchall()


def apply_coupon(coupon: dict, total_cents: int) -> int:
    """The total after the discount. A coupon works at most `max_uses` times."""
    if coupon["used"] > coupon["max_uses"]:
        raise ValueError("this coupon has been used up")
    discount = total_cents * coupon["percent"] // 100
    coupon["used"] += 1
    return total_cents - discount
