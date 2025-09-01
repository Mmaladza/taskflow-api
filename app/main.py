from fastapi import FastAPI
from app.routers import auth, projects, tasks, comments, stats, export
from app.database import init_db
from app.middleware import RateLimitMiddleware

app = FastAPI(title="TaskFlow API", version="1.2.0")
app.add_middleware(RateLimitMiddleware, requests_per_minute=120)

@app.on_event("startup")
def startup():
    init_db()

app.include_router(auth.router,     prefix="/auth",     tags=["auth"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(tasks.router,    prefix="/tasks",    tags=["tasks"])
app.include_router(comments.router, prefix="",          tags=["comments"])
app.include_router(stats.router,    prefix="",          tags=["stats"])
app.include_router(export.router,   prefix="",          tags=["export"])

@app.get("/health")
def health():
    return {"status": "ok", "version": "1.2.0"}
