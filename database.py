import sqlite3
from datetime import datetime

DB_NAME = "expenses.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():

    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            created_at TEXT,

            technician TEXT,

            category TEXT,

            amount REAL NOT NULL,

            currency TEXT,

            description TEXT,

            source TEXT

        )
    """)

    conn.commit()
    conn.close()


def save_expenses(expenses, technician, source):

    conn = get_connection()

    saved = 0

    for expense in expenses:

        amount = expense.get("amount")

        if (
            expense.get("amount_is_clear") is True
            and isinstance(amount, (int, float))
            and not isinstance(amount, bool)
            and amount > 0
        ):

            conn.execute("""
                INSERT INTO expenses
                (created_at, technician, category,
                 amount, currency, description, source)

                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                datetime.now().isoformat(),
                technician,
                expense["category"],
                amount,
                expense.get("currency", "EGP"),
                expense.get("description", ""),
                source
            ))

            saved += 1

    conn.commit()
    conn.close()

    return saved


def get_expenses():

    conn = get_connection()

    conn.row_factory = sqlite3.Row

    rows = conn.execute(
        "SELECT * FROM expenses ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return [dict(row) for row in rows]