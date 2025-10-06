def test_stats_empty(client, auth_headers):
    r = client.get("/stats", headers=auth_headers)
    assert r.status_code == 200
    assert r.json()["total_tasks"] == 0

def test_stats_after_tasks(client, auth_headers):
    client.post("/tasks/", json={"title":"A","status":"todo"},        headers=auth_headers)
    client.post("/tasks/", json={"title":"B","status":"in_progress"}, headers=auth_headers)
    r = client.get("/stats", headers=auth_headers)
    d = r.json()
    assert d["total_tasks"] == 2
    assert d["by_status"]["todo"] == 1
    assert d["by_status"]["in_progress"] == 1
