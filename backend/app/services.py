import time

from app.database import get_schema, execute_query
from app.llm_service import generate_sql
from app.sql_validator import validate_sql


def answer_question(question: str, previous_context: str = ""):
    schema = get_schema()

    start = time.perf_counter()

    sql = generate_sql(
        question=question,
        schema=schema,
        previous_context=previous_context,
    )

    sql = validate_sql(sql)
    corrected = False

    try:
        result = execute_query(sql)

    except Exception as first_error:
        # One controlled correction attempt.
        corrected = True

        corrected_sql = generate_sql(
            question=question,
            schema=schema,
            previous_context=previous_context,
            error=str(first_error),
            failed_sql=sql,
        )

        sql = validate_sql(corrected_sql)
        result = execute_query(sql)

    elapsed = (time.perf_counter() - start) * 1000

    return {
        "sql": sql,
        "explanation": (
            "This query was generated from your question, "
            "validated as a read-only query and executed "
            "against the connected database."
        ),
        "columns": result["columns"],
        "rows": result["rows"],
        "row_count": len(result["rows"]),
        "execution_time_ms": round(elapsed, 2),
        "corrected": corrected,
    }