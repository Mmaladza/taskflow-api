import pytest
from fastapi.testclient import TestClient
from app.main import app
from app import database
import tempfile, os
from pathlib import Path

@pytest.fixture(autouse=True)
def temp_db(tmp_path):
    db = tmp_path / "test.db"
    database.DB_PATH = db
    database.init_db()
    yield
    db.unlink(missing_ok=True)

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def auth_headers(client):
    client.post("/auth/register", json={"username":"testuser","email":"t@t.com","password":"secret123"})
    r = client.post("/auth/login", json={"username":"testuser","password":"secret123"})
    token = r.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
