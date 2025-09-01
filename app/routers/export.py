import csv, io
from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from app.database import get_conn
from app.auth import current_user

router = APIRouter()

@router.get("/tasks/export/csv")
def export_csv(user=Depends(current_user)):
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM tasks ORDER BY created DESC").fetchall()
    buf = io.StringIO()
    if rows:
        writer = csv.DictWriter(buf, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows([dict(r) for r in rows])
    buf.seek(0)
    return StreamingResponse(buf, media_type="text/csv",
                             headers={"Content-Disposition": "attachment; filename=tasks.csv"})
