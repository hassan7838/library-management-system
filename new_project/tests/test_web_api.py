from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_login_success():
    response = client.post("/login", data={"password": "test-password"}, follow_redirects=False)
    assert response.status_code == 303
    assert "library_session" in response.cookies

def test_api_requires_login():
    client.cookies.clear()
    response = client.get("/api/books")
    assert response.status_code == 401

def test_login_and_api_flow():
    login = client.post("/login", data={"password": "test-password"}, follow_redirects=False)
    client.cookies.update(login.cookies)
    book = client.post("/api/books", json={"title":"Test Book","author":"Tester","copies":1})
    assert book.status_code == 200
    member = client.post("/api/members", json={"name":"Test Member"})
    assert member.status_code == 200
