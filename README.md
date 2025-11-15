# taskflow-api

Full-featured REST API for task and project management.

## Features
- JWT authentication (register / login)
- Projects and tasks CRUD
- Task filtering, pagination, search
- Comments on tasks
- Statistics and overdue alerts
- CSV export
- Rate limiting (120 req/min)
- Docker support

## Stack
- **FastAPI** + **Pydantic v2**
- **SQLite** (zero-config, file-based)
- **python-jose** for JWT
- **passlib[bcrypt]** for passwords
- **pytest** + **httpx** for tests

## Quick start

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
# API docs: http://localhost:8000/docs
```

## Docker

```bash
docker-compose up --build
```

## API Overview

| Method | Path | Description |
|--------|------|-------------|
| POST | `/auth/register` | Create account |
| POST | `/auth/login` | Get JWT token |
| GET  | `/projects/` | List projects |
| POST | `/projects/` | Create project |
| GET  | `/tasks/?status=todo&page=1` | List tasks |
| POST | `/tasks/` | Create task |
| PATCH | `/tasks/{id}` | Update task |
| POST | `/tasks/{id}/complete` | Mark done |
| GET  | `/tasks/export/csv` | Download CSV |
| GET  | `/stats` | Summary stats |

## Running tests

```bash
pytest tests/ -v
```
