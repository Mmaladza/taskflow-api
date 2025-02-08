from fastapi import APIRouter, HTTPException, Depends, Query
from pydantic import BaseModel
from typing import Optional, List
from app.database import get_conn
from app.auth import current_user

router = APIRouter()

class TaskIn(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = "todo"
    priority: int = 1
    project_id: Optional[int] = None
    due_date: Optional[str] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[int] = None
    due_date: Optional[str] = None

@router.get("/")
def list_tasks(
    status:     Optional[str] = Query(None),
    project_id: Optional[int] = Query(None),
    priority:   Optional[int] = Query(None),
    q:          Optional[str] = Query(None, description="Search title"),
    page:       int = Query(1, ge=1),
    per_page:   int = Query(20, ge=1, le=100),
    user=Depends(current_user)
):
    sql    = "SELECT t.* FROM tasks t WHERE 1=1"
    params = []
    if status:     sql += " AND t.status=?";     params.append(status)
    if project_id: sql += " AND t.project_id=?"; params.append(project_id)
    if priority:   sql += " AND t.priority=?";   params.append(priority)
    if q:          sql += " AND t.title LIKE ?";  params.append(f"%{q}%")
    sql += " ORDER BY t.priority DESC, t.created DESC LIMIT ? OFFSET ?"
    params += [per_page, (page - 1) * per_page]
    with get_conn() as conn:
        rows  = conn.execute(sql, params).fetchall()
        total = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    return {"items": [dict(r) for r in rows], "total": total, "page": page, "per_page": per_page}

@router.post("/", status_code=201)
def create_task(body: TaskIn, user=Depends(current_user)):
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO tasks(title,description,status,priority,project_id,due_date) VALUES(?,?,?,?,?,?)",
            (body.title, body.description, body.status, body.priority, body.project_id, body.due_date)
        )
    return {"id": cur.lastrowid, "title": body.title}

@router.get("/{tid}")
def get_task(tid: int, user=Depends(current_user)):
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM tasks WHERE id=?", (tid,)).fetchone()
    if not row: raise HTTPException(404, "Task not found")
    return dict(row)

@router.patch("/{tid}")
def update_task(tid: int, body: TaskUpdate, user=Depends(current_user)):
    fields = {k: v for k, v in body.model_dump().items() if v is not None}
    if not fields: raise HTTPException(400, "Nothing to update")
    set_clause = ", ".join(f"{k}=?" for k in fields)
    with get_conn() as conn:
        conn.execute(
            f"UPDATE tasks SET {set_clause}, updated=datetime('now') WHERE id=?",
            [*fields.values(), tid]
        )
    return {"updated": tid}

@router.post("/{tid}/complete")
def complete_task(tid: int, user=Depends(current_user)):
    with get_conn() as conn:
        conn.execute("UPDATE tasks SET status='done', updated=datetime('now') WHERE id=?", (tid,))
    return {"message": "Task completed"}

@router.delete("/{tid}", status_code=204)
def delete_task(tid: int, user=Depends(current_user)):
    with get_conn() as conn:
        conn.execute("DELETE FROM tasks WHERE id=?", (tid,))
