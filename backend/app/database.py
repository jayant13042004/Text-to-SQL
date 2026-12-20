import sqlite3
from pathlib import Path

from app.config import settings


def get_database_path():
    path = Path(settings.database_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def create_database():
    path = get_database_path()

    if path.exists():
        return

    connection = sqlite3.connect(path)
    cursor = connection.cursor()

    cursor.executescript("""
    CREATE TABLE customers (
        customer_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        city TEXT,
        state TEXT,
        signup_date TEXT
    );

    CREATE TABLE products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        category TEXT,
        price REAL
    );

    CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        order_date TEXT,
        status TEXT,
        FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
    );

    CREATE TABLE order_items (
        item_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        unit_price REAL,
        FOREIGN KEY(order_id) REFERENCES orders(order_id),
        FOREIGN KEY(product_id) REFERENCES products(product_id)
    );
    """)

    customers = [
        (1, "Aarav", "Mumbai", "Maharashtra", "2025-01-10"),
        (2, "Priya", "Pune", "Maharashtra", "2025-01-15"),
        (3, "Rahul", "Bengaluru", "Karnataka", "2025-02-01"),
        (4, "Sneha", "Hyderabad", "Telangana", "2025-02-12"),
        (5, "Arjun", "Delhi", "Delhi", "2025-03-05"),
        (6, "Ananya", "Chennai", "Tamil Nadu", "2025-03-18"),
        (7, "Rohan", "Nagpur", "Maharashtra", "2025-04-01"),
        (8, "Meera", "Jaipur", "Rajasthan", "2025-04-10"),
    ]

    products = [
        (1, "Laptop", "Electronics", 65000),
        (2, "Smartphone", "Electronics", 25000),
        (3, "Headphones", "Electronics", 2500),
        (4, "Office Chair", "Furniture", 8000),
        (5, "Desk", "Furniture", 12000),
        (6, "Notebook", "Stationery", 100),
        (7, "Backpack", "Accessories", 1800),
        (8, "Monitor", "Electronics", 15000),
    ]

    orders = [
        (1, 1, "2025-01-12", "delivered"),
        (2, 2, "2025-01-20", "delivered"),
        (3, 3, "2025-02-05", "delivered"),
        (4, 4, "2025-02-15", "cancelled"),
        (5, 5, "2025-03-10", "delivered"),
        (6, 1, "2025-03-20", "delivered"),
        (7, 6, "2025-04-05", "delivered"),
        (8, 7, "2025-04-15", "processing"),
        (9, 8, "2025-05-01", "delivered"),
        (10, 2, "2025-05-12", "delivered"),
        (11, 3, "2025-06-01", "delivered"),
        (12, 5, "2025-06-10", "delivered"),
    ]

    order_items = [
        (1, 1, 1, 1, 65000),
        (2, 1, 3, 2, 2500),
        (3, 2, 2, 1, 25000),
        (4, 2, 7, 1, 1800),
        (5, 3, 4, 1, 8000),
        (6, 3, 5, 1, 12000),
        (7, 4, 2, 1, 25000),
        (8, 5, 8, 2, 15000),
        (9, 6, 1, 1, 65000),
        (10, 6, 6, 10, 100),
        (11, 7, 3, 1, 2500),
        (12, 7, 7, 2, 1800),
        (13, 8, 5, 1, 12000),
        (14, 9, 4, 2, 8000),
        (15, 10, 2, 1, 25000),
        (16, 10, 3, 1, 2500),
        (17, 11, 8, 1, 15000),
        (18, 12, 1, 1, 65000),
    ]

    cursor.executemany(
        "INSERT INTO customers VALUES (?, ?, ?, ?, ?)", customers
    )
    cursor.executemany(
        "INSERT INTO products VALUES (?, ?, ?, ?)", products
    )
    cursor.executemany(
        "INSERT INTO orders VALUES (?, ?, ?, ?)", orders
    )
    cursor.executemany(
        "INSERT INTO order_items VALUES (?, ?, ?, ?, ?)", order_items
    )

    connection.commit()
    connection.close()


def get_schema():
    path = get_database_path()
    connection = sqlite3.connect(path)
    cursor = connection.cursor()

    tables = cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """).fetchall()

    schema_parts = []

    for (table_name,) in tables:
        columns = cursor.execute(
            f"PRAGMA table_info('{table_name}')"
        ).fetchall()

        column_names = [
            f"{column[1]} ({column[2]})"
            for column in columns
        ]

        schema_parts.append(
            f"Table: {table_name}\nColumns: {', '.join(column_names)}"
        )

    connection.close()
    return "\n\n".join(schema_parts)


def execute_query(sql: str):
    path = get_database_path()

    connection = sqlite3.connect(
        f"file:{path.resolve()}?mode=ro",
        uri=True
    )
    connection.row_factory = sqlite3.Row

    # Block write operations and administrative commands.
    denied_actions = {
        sqlite3.SQLITE_INSERT,
        sqlite3.SQLITE_UPDATE,
        sqlite3.SQLITE_DELETE,
        sqlite3.SQLITE_CREATE_TABLE,
        sqlite3.SQLITE_DROP_TABLE,
        sqlite3.SQLITE_ALTER_TABLE,
        sqlite3.SQLITE_ATTACH,
        sqlite3.SQLITE_DETACH,
        sqlite3.SQLITE_PRAGMA,
    }

    def authorizer(action, arg1, arg2, database, trigger):
        if action in denied_actions:
            return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK

    connection.set_authorizer(authorizer)

    try:
        cursor = connection.execute(sql)
        rows = cursor.fetchmany(settings.max_rows)

        return {
            "columns": [column[0] for column in cursor.description or []],
            "rows": [dict(row) for row in rows],
        }
    finally:
        connection.close()