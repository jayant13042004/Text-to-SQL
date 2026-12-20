from pydantic import BaseModel, Field
from typing import Any


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1000)
    previous_context: str = ""


class AskResponse(BaseModel):
    sql: str
    explanation: str
    columns: list[str]
    rows: list[dict[str, Any]]
    row_count: int
    execution_time_ms: float
    corrected: bool = False


class SchemaResponse(BaseModel):
    schema: str