from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from app.database import get_conn
from app.auth import current_user

router = APIRouter()

class ProjectIn(BaseModel):
    name: str
    description: Optional[str] = None

@router.get("/")
def list_projects(user=Depends(current_user)):
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM projects WHERE owner_id=? ORDER BY created DESC",
            (user["id"],)
        ).fetchall()
    return [dict(r) for r in rows]

@router.post("/", status_code=201)
def create_project(body: ProjectIn, user=Depends(current_user)):
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO projects(name, description, owner_id) VALUES(?,?,?)",
            (body.name, body.description, user["id"])
        )
    return {"id": cur.lastrowid, "name": body.name}

@router.get("/{pid}")
def get_project(pid: int, user=Depends(current_user)):
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM projects WHERE id=? AND owner_id=?",
                           (pid, user["id"])).fetchone()
    if not row: raise HTTPException(404, "Project not found")
    return dict(row)

@router.delete("/{pid}", status_code=204)
def delete_project(pid: int, user=Depends(current_user)):
    with get_conn() as conn:
        conn.execute("DELETE FROM projects WHERE id=? AND owner_id=?", (pid, user["id"]))
