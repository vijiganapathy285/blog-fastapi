from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_read_root_returns_running_message():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Blog API is running"}


def test_openapi_schema_is_available():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    assert schema["info"]["title"] == "Blog API"
    assert "/" in schema["paths"]


def test_protected_post_creation_requires_bearer_token():
    response = client.post("/posts/", json={"title": "Demo", "content": "Demo content"})
    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"


def test_middleware_sets_process_headers():
    response = client.get("/")
    assert response.status_code == 200
    assert "X-Process-Time" in response.headers
    assert "X-Request-ID" in response.headers
