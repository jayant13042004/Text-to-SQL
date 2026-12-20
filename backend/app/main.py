from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import create_database, get_schema
from app.schemas import AskRequest, AskResponse, SchemaResponse
from app.services import answer_question

app = FastAPI(
    title="AI Database Analyst API",
    description="Natural language interface for SQL databases.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        settings.frontend_url,
        "http://localhost:5173",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.on_event("startup")
def startup():
    create_database()


@app.get("/api/health")
def health():
    return {"status": "healthy"}


@app.get("/api/schema", response_model=SchemaResponse)
def schema():
    return {"schema": get_schema()}


@app.post("/api/ask", response_model=AskResponse)
def ask(request: AskRequest):
    try:
        result = answer_question(
            question=request.question,
            previous_context=request.previous_context,
        )
        return result

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to process question: {str(error)}",
        )