from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from app.database import get_conn
from app.auth import hash_password, verify_password, create_token

router = APIRouter()

class RegisterIn(BaseModel):
    username: str
    email: str
    password: str

class LoginIn(BaseModel):
    username: str
    password: str

@router.post("/register", status_code=201)
def register(body: RegisterIn):
    try:
        with get_conn() as conn:
            conn.execute(
                "INSERT INTO users(username, email, password) VALUES(?,?,?)",
                (body.username, body.email, hash_password(body.password))
            )
        return {"message": "User created"}
    except Exception:
        raise HTTPException(400, "Username or email already taken")

@router.post("/login")
def login(body: LoginIn):
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM users WHERE username=?", (body.username,)
        ).fetchone()
    if not row or not verify_password(body.password, row["password"]):
        raise HTTPException(401, "Invalid credentials")
    token = create_token({"sub": str(row["id"]), "username": row["username"]})
    return {"access_token": token, "token_type": "bearer"}
