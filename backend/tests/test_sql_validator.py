import pytest

from app.sql_validator import validate_sql


def test_valid_select():
    sql = "SELECT name FROM customers"
    assert "SELECT" in validate_sql(sql).upper()


def test_valid_join():
    sql = """
    SELECT customers.name, orders.order_id
    FROM customers
    JOIN orders
    ON customers.customer_id = orders.customer_id
    """
    assert "JOIN" in validate_sql(sql).upper()


@pytest.mark.parametrize(
    "sql",
    [
        "DELETE FROM customers",
        "DROP TABLE customers",
        "UPDATE customers SET city = 'Pune'",
        "INSERT INTO customers VALUES (10, 'Test', 'Pune', 'MH', '2025-01-01')",
    ],
)
def test_reject_unsafe_queries(sql):
    with pytest.raises(ValueError):
        validate_sql(sql)


def test_reject_multiple_statements():
    with pytest.raises(ValueError):
        validate_sql("SELECT * FROM customers; DROP TABLE customers")