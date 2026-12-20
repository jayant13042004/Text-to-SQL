import sqlglot
from sqlglot import exp


def validate_sql(sql: str) -> str:
    sql = sql.strip()

    if not sql:
        raise ValueError("Generated SQL is empty.")

    # Only allow one SQL statement.
    statements = sqlglot.parse(sql, read="sqlite")

    if len(statements) != 1:
        raise ValueError("Only one SQL statement is allowed.")

    parsed = statements[0]

    # Only SELECT queries, including SELECT-based CTEs.
    if not isinstance(parsed, exp.Query):
        raise ValueError("Only SELECT queries are permitted.")

    forbidden_nodes = (
        exp.Insert,
        exp.Update,
        exp.Delete,
        exp.Create,
        exp.Drop,
        exp.Alter,
        exp.Command,
    )

    for node in parsed.walk():
        if isinstance(node, forbidden_nodes):
            raise ValueError("Unsafe SQL operation detected.")

    return parsed.sql(dialect="sqlite")