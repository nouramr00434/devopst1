import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c

def test_home(client):
    r = client.get("/")
    assert r.status_code == 200
    assert r.json["service"] == "Task API"

def test_health(client):
    assert client.get("/health").json["status"] == "healthy"

def test_create_task(client):
    r = client.post("/api/tasks", json={"title": "Build CI"})
    assert r.status_code == 201
    assert r.json["title"] == "Build CI"

def test_reject_empty_title(client):
    assert client.post("/api/tasks", json={"title": " "}).status_code == 400

def test_update_missing_task(client):
    assert client.patch("/api/tasks/999", json={"completed": True}).status_code == 404
