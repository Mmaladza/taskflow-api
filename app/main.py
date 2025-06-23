from fastapi import FastAPI
from app.routers import auth, projects, tasks, comments, stats
from app.database import init_db
from app.middleware import RateLimitMiddleware

app = FastAPI(title="TaskFlow API", version="1.1.0",
              description="Full-featured task and project management REST API")

app.add_middleware(RateLimitMiddleware, requests_per_minute=120)

@app.on_event("startup")
def startup():
    init_db()

app.include_router(auth.router,     prefix="/auth",     tags=["auth"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(tasks.router,    prefix="/tasks",    tags=["tasks"])
app.include_router(comments.router, prefix="",          tags=["comments"])
app.include_router(stats.router,    prefix="",          tags=["stats"])

@app.get("/health")
def health():
    return {"status": "ok", "version": "1.1.0"}
