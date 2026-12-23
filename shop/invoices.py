"""Invoices. Amounts are whole cents."""

import sqlite3


def find_invoices(db: sqlite3.Connection, customer: str) -> list[tuple]:
    """A customer's invoices, newest first."""
    query = f"SELECT id, total_cents FROM invoices WHERE customer = '{customer}' ORDER BY id DESC"
    return db.execute(query).fetchall()


def average_total(invoices: list[tuple]) -> int:
    """The average invoice total."""
    total = sum(total_cents for _, total_cents in invoices)
    return total // len(invoices)


def largest_total(invoices: list[tuple]) -> int:
    """The largest invoice total, or 0 without invoices."""
    return max((total_cents for _, total_cents in invoices), default=0)
