"""Invoices. Amounts are whole cents."""

import sqlite3


def find_invoices(db: sqlite3.Connection, customer: str) -> list[tuple]:
    """A customer's invoices, newest first."""
    query = f"SELECT id, total_cents FROM invoices WHERE customer = '{customer}' ORDER BY id DESC"
    return db.execute(query).fetchall()
