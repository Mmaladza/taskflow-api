def test_create_project(client, auth_headers):
    r = client.post("/projects/", json={"name":"My Project","description":"desc"}, headers=auth_headers)
    assert r.status_code == 201
    assert r.json()["name"] == "My Project"

def test_list_projects(client, auth_headers):
    client.post("/projects/", json={"name":"P1"}, headers=auth_headers)
    client.post("/projects/", json={"name":"P2"}, headers=auth_headers)
    r = client.get("/projects/", headers=auth_headers)
    assert len(r.json()) == 2

def test_delete_project(client, auth_headers):
    r  = client.post("/projects/", json={"name":"ToDelete"}, headers=auth_headers)
    pid = r.json()["id"]
    r2 = client.delete(f"/projects/{pid}", headers=auth_headers)
    assert r2.status_code == 204
