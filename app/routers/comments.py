from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from app.database import get_conn
from app.auth import current_user

router = APIRouter()

class CommentIn(BaseModel):
    body: str

@router.get("/tasks/{tid}/comments")
def list_comments(tid: int, user=Depends(current_user)):
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT c.*, u.username FROM task_comments c "
            "JOIN users u ON u.id=c.user_id WHERE c.task_id=? ORDER BY c.created",
            (tid,)
        ).fetchall()
    return [dict(r) for r in rows]

@router.post("/tasks/{tid}/comments", status_code=201)
def add_comment(tid: int, body: CommentIn, user=Depends(current_user)):
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO task_comments(task_id, user_id, body) VALUES(?,?,?)",
            (tid, user["id"], body.body)
        )
    return {"id": cur.lastrowid}

@router.delete("/comments/{cid}", status_code=204)
def delete_comment(cid: int, user=Depends(current_user)):
    with get_conn() as conn:
        conn.execute("DELETE FROM task_comments WHERE id=? AND user_id=?", (cid, user["id"]))
