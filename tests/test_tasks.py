def test_create_and_list_task(client, auth_headers):
    r = client.post("/tasks/", json={"title":"Buy milk","priority":2}, headers=auth_headers)
    assert r.status_code == 201
    r2 = client.get("/tasks/", headers=auth_headers)
    assert r2.status_code == 200
    items = r2.json()["items"]
    assert any(t["title"] == "Buy milk" for t in items)

def test_complete_task(client, auth_headers):
    r = client.post("/tasks/", json={"title":"Task X"}, headers=auth_headers)
    tid = r.json()["id"]
    r2 = client.post(f"/tasks/{tid}/complete", headers=auth_headers)
    assert r2.status_code == 200
    r3 = client.get(f"/tasks/{tid}", headers=auth_headers)
    assert r3.json()["status"] == "done"

def test_filter_by_status(client, auth_headers):
    client.post("/tasks/", json={"title":"A","status":"todo"},        headers=auth_headers)
    client.post("/tasks/", json={"title":"B","status":"in_progress"}, headers=auth_headers)
    r = client.get("/tasks/?status=todo", headers=auth_headers)
    items = r.json()["items"]
    assert all(t["status"] == "todo" for t in items)
