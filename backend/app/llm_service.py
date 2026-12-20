from google import genai

from app.config import settings


def generate_sql(
    question: str,
    schema: str,
    previous_context: str = "",
    error: str = "",
    failed_sql: str = "",
) -> str:

    if not settings.gemini_api_key:
        raise RuntimeError("GEMINI_API_KEY is not configured.")

    client = genai.Client(api_key=settings.gemini_api_key)

    prompt = f"""
You are an expert SQLite query generator.

Your task is to convert the user's natural language question
into a correct SQLite SELECT query.

DATABASE SCHEMA:
{schema}

PREVIOUS CONVERSATION CONTEXT:
{previous_context or "None"}

USER QUESTION:
{question}

FAILED SQL:
{failed_sql or "None"}

EXECUTION ERROR:
{error or "None"}

RULES:
1. Generate only a SELECT query.
2. Use only tables and columns present in the schema.
3. Use correct SQLite syntax.
4. Never generate INSERT, UPDATE, DELETE, DROP, ALTER or CREATE.
5. Do not invent data or columns.
6. For revenue, use order_items.quantity * order_items.unit_price.
7. Exclude cancelled orders from revenue calculations.
8. If the question is ambiguous, make a reasonable assumption.
9. Return ONLY SQL. No Markdown or explanation.
"""

    response = client.models.generate_content(
        model=settings.gemini_model,
        contents=prompt,
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text.strip().replace("```sql", "").replace("```", "").strip()