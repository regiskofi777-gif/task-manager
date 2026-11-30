import pytest 
from fastapi.testclient import TestClient

from app.main import app
from app.store import task_store

@pytest.fixture(autouse=True)
def reset_store():
    task_store._tasks.clear()
    task_store._next_id = 1
    yield

@pytest.fixture
def client():
    return TestClient(app)

def test_create_task(client):
    response = client.post(
        "/tasks",
        json={"title": "Première tâche", "description": "Tester l'API"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Première tâche"
    assert data["description"] == "Tester l'API"
    assert data["status"] == "todo"
    assert "created_at" in data
    assert "updated_at" in data

"""JE DOIS RESSAISIR CE QUI SUIT"""

def test_list_tasks_empty(client):
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []

def test_list_tasks_after_create(client):
    client.post("/tasks", json={"title": "Tâche A"})
    client.post("/tasks", json={"title": "Tâche B"})
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2 
    assert data[0]["title"] == "Tâche A"
    assert data[1]["title"] == "Tâche B"

def test_get_task_by_id(client):
    created = client.post("/tasks", json={"title": "Cible"}).json()
    response = client.get(f"/tasks/{created['id']}")
    assert response.status_code == 200
    assert response.json()["title"] == "Cible"

def test_get_task_not_found(client):
    response = client.get("/tasks/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Task 999 not found"

def test_patch_task_partial(client):
    created = client.post(
        "/tasks",
        json={"title": "Original", "description": "Desc originale"},
    ).json()
    response = client.patch(
        f"/tasks/{created['id']}",
        json={"status": "in_progress"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Original"
    assert data["description"] == "Desc originale"
    assert data["status"] == "in_progress"
    assert data["updated_at"] != created["updated_at"]

def test_delete_task(client):
    created = client.post("/tasks", json={"title": "A supprimer"}).json()
    response = client.delete(f"/tasks/{created['id']}")
    assert response.status_code == 204
    assert client.get(f"/tasks/{created['id']}").status_code == 404

def test_create_task_validation_error(client):
    response =client.post("/tasks", json={"title": ""})
    assert response.status_code == 422