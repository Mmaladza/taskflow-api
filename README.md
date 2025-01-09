# taskflow-api

REST API for task and project management.

## Stack
- **FastAPI** – web framework
- **SQLite** + raw SQL – persistence
- **JWT** – authentication
- **pytest** – testing

## Quick start

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API docs at `http://localhost:8000/docs`
