# Project overview
REST API for managing work orders, built with FastAPI and Pydantic. Groq is used to summarize work order descriptions.

Features: create (auto-generated ID), list all, get by ID, update status, summarize description.

Stack: Python 3.14, uv.

# Commands
- `uv sync`: install dependencies
- `uv run uvicorn app.main:app --reload`: run the server at http://127.0.0.1:8000

# Folder structure
- `app/__init__.py`: package marker, keep empty
- `app/main.py`: FastAPI app, endpoints and exception handlers
- `app/schemas.py`: Pydantic models and the status enum
- `app/models.py`: in-memory storage and the create, read and update functions (no Pydantic models here)
- `app/services.py`: Groq summarization

# Code conventions
- Classes use PascalCase, named by entity and purpose: `WorkOrderCreate`, `WorkOrderResponse`
- Functions and variables use snake_case; function names start with a verb
- Work order endpoint functions end in `_endpoint`
- Add type hints to new functions, including return types
- Validate request bodies and shape responses with Pydantic models from `schemas.py`
- Storage is a dictionary of dicts in `models.py`. Do not add a database or change this unless asked
- Valid statuses: `Open`, `In Progress`, `Completed` (`WorkOrderStatus`)

# Error handling
- Raise `HTTPException`; the handlers in `main.py` format the response
- Error fields: `error`, `message`, `status_code` (validation errors also include `details`)
- Missing work order: 404. Invalid input: 422
- Groq failures: 502, or 503 for rate limit and connection errors. Log them with `logging.exception`

# Secrets
- Never hardcode keys, tokens or passwords, including in this file
- Load secrets from environment variables (`.env`)
- Never print, overwrite or commit `.env`
- Add each new variable name to `.env.example` with a placeholder value

# How to verify changes
There are no automated tests yet. Start the server and use http://127.0.0.1:8000/docs to check:
1. A valid request succeeds
2. Invalid input returns 422
3. A missing ID returns 404

# Working rules
- Ask before assuming requirements or inventing data
- Propose a plan and wait for approval before editing code