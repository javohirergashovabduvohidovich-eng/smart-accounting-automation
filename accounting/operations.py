import sqlite3
from pathlib import Path
from decimal import Decimal, InvalidOperation
from datetime import datetime


DB_PATH = Path(__file__).resolve().parent.parent / "accounting.db"


def initialize_database():
    """Create accounting database and transactions table."""

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_type TEXT NOT NULL,
                amount TEXT NOT NULL,
                description TEXT NOT NULL,
                transaction_date TEXT NOT NULL
            )
        """)


def add_transaction(transaction_type, amount, description):
    """Register income or expense."""

    if transaction_type not in ("income", "expense"):
        raise ValueError("Transaction type must be income or expense.")

    try:
        amount = Decimal(str(amount))
    except InvalidOperation:
        raise ValueError("Invalid transaction amount.")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    if not description.strip():
        raise ValueError("Description cannot be empty.")

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            INSERT INTO transactions
            (transaction_type, amount, description, transaction_date)
            VALUES (?, ?, ?, ?)
        """, (
            transaction_type,
            str(amount),
            description.strip(),
            datetime.now().isoformat(timespec="seconds")
        ))


def get_summary():
    """Calculate total income, expenses and profit."""

    income = Decimal("0")
    expenses = Decimal("0")

    with sqlite3.connect(DB_PATH) as connection:
        records = connection.execute("""
            SELECT transaction_type, amount
            FROM transactions
        """).fetchall()

    for transaction_type, amount in records:
        if transaction_type == "income":
            income += Decimal(amount)
        else:
            expenses += Decimal(amount)

    return {
        "income": income,
        "expenses": expenses,
        "profit": income - expenses
    }


def get_transactions():
    """Return transaction history."""

    with sqlite3.connect(DB_PATH) as connection:
        return connection.execute("""
            SELECT * FROM transactions
            ORDER BY id DESC
        """).fetchall()


initialize_database()
