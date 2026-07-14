"""Testes automatizados do CRUD de tarefas e validação de entradas."""


def test_health_check(client):
    """A rota /health deve responder 200 e indicar o serviço no ar."""
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_create_task_success(client):
    """Deve ser possível criar uma tarefa com dados válidos."""
    payload = {
        "title": "Inspecionar hidrante do CAD-12",
        "priority": "Alta",
        "assigned_to": "Equipe SHE",
    }
    res = client.post("/api/tasks", json=payload)
    data = res.get_json()

    assert res.status_code == 201
    assert data["title"] == payload["title"]
    assert data["priority"] == "Alta"
    assert data["status"] == "A Fazer"  # valor padrão


def test_create_task_without_title_fails(client):
    """Título é obrigatório: requisição sem 'title' deve retornar 400."""
    res = client.post("/api/tasks", json={"priority": "Baixa"})
    assert res.status_code == 400
    assert "title" in res.get_json()["error"]


def test_create_task_invalid_priority_fails(client):
    """Prioridade fora da lista permitida deve ser rejeitada (validação de entrada)."""
    res = client.post("/api/tasks", json={"title": "Tarefa X", "priority": "Urgentíssima"})
    assert res.status_code == 400


def test_list_tasks_returns_created_items(client):
    """A listagem deve refletir as tarefas criadas."""
    client.post("/api/tasks", json={"title": "Tarefa 1"})
    client.post("/api/tasks", json={"title": "Tarefa 2"})

    res = client.get("/api/tasks")
    assert res.status_code == 200
    assert len(res.get_json()) == 2


def test_list_tasks_filter_by_status(client):
    """Filtro por status via query string deve funcionar corretamente."""
    client.post("/api/tasks", json={"title": "A", "status": "A Fazer"})
    client.post("/api/tasks", json={"title": "B", "status": "Concluído"})

    res = client.get("/api/tasks?status=Concluído")
    data = res.get_json()
    assert len(data) == 1
    assert data[0]["title"] == "B"


def test_get_single_task(client):
    """Deve retornar uma tarefa específica pelo id."""
    created = client.post("/api/tasks", json={"title": "Tarefa única"}).get_json()
    res = client.get(f"/api/tasks/{created['id']}")
    assert res.status_code == 200
    assert res.get_json()["id"] == created["id"]


def test_get_nonexistent_task_returns_404(client):
    """Buscar um id inexistente deve retornar 404."""
    res = client.get("/api/tasks/9999")
    assert res.status_code == 404


def test_update_task_status(client):
    """Deve ser possível mover uma tarefa entre colunas do Kanban (update de status)."""
    created = client.post("/api/tasks", json={"title": "Mover tarefa"}).get_json()
    res = client.patch(f"/api/tasks/{created['id']}", json={"status": "Em Progresso"})
    assert res.status_code == 200
    assert res.get_json()["status"] == "Em Progresso"


def test_update_task_invalid_status_fails(client):
    """Atualizar para um status inválido deve ser rejeitado."""
    created = client.post("/api/tasks", json={"title": "Tarefa"}).get_json()
    res = client.patch(f"/api/tasks/{created['id']}", json={"status": "Arquivada"})
    assert res.status_code == 400


def test_delete_task(client):
    """Deve ser possível excluir uma tarefa existente."""
    created = client.post("/api/tasks", json={"title": "Tarefa a excluir"}).get_json()
    res = client.delete(f"/api/tasks/{created['id']}")
    assert res.status_code == 200

    res_get = client.get(f"/api/tasks/{created['id']}")
    assert res_get.status_code == 404


def test_delete_nonexistent_task_returns_404(client):
    """Excluir um id inexistente deve retornar 404, não 500."""
    res = client.delete("/api/tasks/9999")
    assert res.status_code == 404
