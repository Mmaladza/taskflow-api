from fastapi import FastAPI
from app.routers import auth, projects, tasks, comments
from app.database import init_db

app = FastAPI(title="TaskFlow API", version="0.3.0",
              description="Task and project management REST API")

@app.on_event("startup")
def startup():
    init_db()

app.include_router(auth.router,     prefix="/auth",     tags=["auth"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(tasks.router,    prefix="/tasks",    tags=["tasks"])
app.include_router(comments.router, prefix="",          tags=["comments"])

@app.get("/health")
def health():
    return {"status": "ok", "version": "0.3.0"}
