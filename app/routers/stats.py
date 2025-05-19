from fastapi import APIRouter, Depends
from app.database import get_conn
from app.auth import current_user

router = APIRouter()

@router.get("/stats")
def get_stats(user=Depends(current_user)):
    with get_conn() as conn:
        total   = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
        by_status = {r["status"]: r["cnt"] for r in conn.execute(
            "SELECT status, COUNT(*) as cnt FROM tasks GROUP BY status").fetchall()}
        overdue = conn.execute(
            "SELECT COUNT(*) FROM tasks WHERE due_date < date('now') AND status != 'done'"
        ).fetchone()[0]
        projects_count = conn.execute("SELECT COUNT(*) FROM projects WHERE owner_id=?",
                                      (user["id"],)).fetchone()[0]
    return {
        "total_tasks":    total,
        "by_status":      by_status,
        "overdue_tasks":  overdue,
        "total_projects": projects_count,
    }

@router.get("/tasks/overdue")
def overdue_tasks(user=Depends(current_user)):
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM tasks WHERE due_date < date('now') AND status != 'done' "
            "ORDER BY due_date ASC"
        ).fetchall()
    return [dict(r) for r in rows]
