from fastapi import APIRouter, HTTPException, Depends, Query
from pydantic import BaseModel
from typing import Optional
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

@router.get("/")
def list_tasks(status: Optional[str] = Query(None),
               project_id: Optional[int] = Query(None),
               user=Depends(current_user)):
    sql = "SELECT t.* FROM tasks t WHERE 1=1"
    params = []
    if status:     sql += " AND t.status=?";     params.append(status)
    if project_id: sql += " AND t.project_id=?"; params.append(project_id)
    sql += " ORDER BY t.priority DESC, t.created DESC"
    with get_conn() as conn:
        rows = conn.execute(sql, params).fetchall()
    return [dict(r) for r in rows]

@router.post("/", status_code=201)
def create_task(body: TaskIn, user=Depends(current_user)):
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO tasks(title,description,status,priority,project_id,due_date) VALUES(?,?,?,?,?,?)",
            (body.title, body.description, body.status, body.priority, body.project_id, body.due_date)
        )
    return {"id": cur.lastrowid, "title": body.title}

@router.patch("/{tid}")
def update_task(tid: int, body: dict, user=Depends(current_user)):
    allowed = {"title","description","status","priority","due_date","assignee_id"}
    fields  = {k: v for k, v in body.items() if k in allowed}
    if not fields: raise HTTPException(400, "No valid fields")
    set_clause = ", ".join(f"{k}=?" for k in fields)
    with get_conn() as conn:
        conn.execute(
            f"UPDATE tasks SET {set_clause}, updated=datetime('now') WHERE id=?",
            [*fields.values(), tid]
        )
    return {"updated": tid}

@router.delete("/{tid}", status_code=204)
def delete_task(tid: int, user=Depends(current_user)):
    with get_conn() as conn:
        conn.execute("DELETE FROM tasks WHERE id=?", (tid,))
