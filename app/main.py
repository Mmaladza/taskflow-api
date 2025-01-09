from fastapi import FastAPI
from app.routers import auth, projects, tasks
from app.database import init_db

app = FastAPI(title="TaskFlow API", version="0.1.0")

@app.on_event("startup")
def startup():
    init_db()

app.include_router(auth.router,     prefix="/auth",     tags=["auth"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(tasks.router,    prefix="/tasks",    tags=["tasks"])

@app.get("/health")
def health():
    return {"status": "ok"}
