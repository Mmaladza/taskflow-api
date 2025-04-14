def test_register(client):
    r = client.post("/auth/register", json={"username":"alice","email":"a@a.com","password":"pass"})
    assert r.status_code == 201

def test_login(client):
    client.post("/auth/register", json={"username":"bob","email":"b@b.com","password":"pass"})
    r = client.post("/auth/login", json={"username":"bob","password":"pass"})
    assert r.status_code == 200
    assert "access_token" in r.json()

def test_login_wrong_password(client):
    client.post("/auth/register", json={"username":"bob","email":"b@b.com","password":"pass"})
    r = client.post("/auth/login", json={"username":"bob","password":"wrong"})
    assert r.status_code == 401
