import pytest

import app as app_module


@pytest.fixture
def client(monkeypatch):
    # Cada teste começa com a lista vazia e o contador de ids reiniciado
    monkeypatch.setattr(app_module, "tasks", [])
    monkeypatch.setattr(app_module, "task_id_control", 1)
    return app_module.app.test_client()


@pytest.fixture
def task_id(client):
    response = client.post("/tasks", json={"title": "Teste Título", "description": "Teste descrição"})
    return response.get_json()["id"]


def test_create_task(client):
    response = client.post("/tasks", json={"title": "Teste Título"})
    assert response.status_code == 200
    data = response.get_json()
    assert "message" in data

    task = client.get(f"/tasks/{data['id']}").get_json()
    assert task == {"id": data["id"], "title": "Teste Título", "description": "", "completed": False}


@pytest.mark.parametrize("payload", [
    {},
    [1],
    {"title": ""},
    {"title": 5},
    {"title": "ok", "description": 5},
])
def test_create_task_invalid(client, payload):
    response = client.post("/tasks", json=payload)
    assert response.status_code == 400
    assert "message" in response.get_json()
    assert client.get("/tasks").get_json()["total_tasks"] == 0


def test_create_task_without_json(client):
    assert client.post("/tasks", data="texto").status_code == 400


def test_get_tasks(client, task_id):
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total_tasks"] == 1
    assert data["tasks"][0]["id"] == task_id


def test_get_task(client, task_id):
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.get_json()["id"] == task_id


def test_update_task(client, task_id):
    payload = {"title": "Atualização título", "description": "Atualização descrição", "completed": True}
    response = client.put(f"/tasks/{task_id}", json=payload)
    assert response.status_code == 200
    assert "message" in response.get_json()

    # nova requisição para ver se os dados realmente foram alterados
    assert client.get(f"/tasks/{task_id}").get_json() == {"id": task_id, **payload}


def test_update_task_partial(client, task_id):
    assert client.put(f"/tasks/{task_id}", json={"completed": True}).status_code == 200
    assert client.get(f"/tasks/{task_id}").get_json() == {
        "id": task_id,
        "title": "Teste Título",
        "description": "Teste descrição",
        "completed": True,
    }


def test_update_task_invalid(client, task_id):
    before = client.get(f"/tasks/{task_id}").get_json()
    response = client.put(f"/tasks/{task_id}", json={"title": "novo", "completed": "sim"})
    assert response.status_code == 400
    assert client.get(f"/tasks/{task_id}").get_json() == before


def test_delete_task(client, task_id):
    assert client.delete(f"/tasks/{task_id}").status_code == 200

    # nova requisição para ver se os dados realmente foram deletados
    assert client.get(f"/tasks/{task_id}").status_code == 404


@pytest.mark.parametrize("method", ["get", "put", "delete"])
def test_task_not_found(client, method):
    kwargs = {"json": {"title": "x"}} if method == "put" else {}
    assert getattr(client, method)("/tasks/999", **kwargs).status_code == 404
