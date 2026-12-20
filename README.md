# AI Database Analyst

An AI-powered database analytics application that converts
natural language questions into SQL queries using Google Gemini.

Users can ask questions about an e-commerce database in plain
English, inspect generated SQL, and view the query results.

## Features

- Natural language to SQL generation using Gemini
- Automatic database schema retrieval
- SQL validation using SQLGlot
- Read-only SQL execution
- One controlled SQL error-correction attempt
- Conversational follow-up context
- Interactive query results
- CSV export
- FastAPI backend
- React + TypeScript frontend
- Pytest unit and integration tests
- Docker support

## Architecture

React frontend communicates with a FastAPI backend.
The backend retrieves the database schema, sends the user's
question to Gemini, validates the generated SQL and executes
the query against SQLite using a read-only connection.

## Tech Stack

- Python
- FastAPI
- Google Gemini API
- Pydantic
- SQLGlot
- SQLite
- React
- TypeScript
- Vite
- Docker
- Pytest

## Project Structure

- `backend/`: API, LLM integration, SQL validation and database
- `frontend/`: React user interface
- `docker-compose.yml`: Local container configuration

## Run Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-database-analyst