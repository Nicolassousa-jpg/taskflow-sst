"""Testes do endpoint de indicadores de desempenho (/api/dashboard).

Adicionado como parte da simulação de mudança de escopo — ver seção
"Gestão de Mudanças" no README.md.
"""


def test_dashboard_empty(client):
    """Sem tarefas cadastradas, os totais devem vir zerados."""
    res = client.get("/api/dashboard")
    data = res.get_json()

    assert res.status_code == 200
    assert data["total_tasks"] == 0
    assert data["open_critical_tasks"] == 0


def test_dashboard_counts_by_status_and_priority(client):
    """Os indicadores devem refletir corretamente as tarefas cadastradas."""
    client.post("/api/tasks", json={"title": "T1", "status": "A Fazer", "priority": "Baixa"})
    client.post("/api/tasks", json={"title": "T2", "status": "Concluído", "priority": "Crítica"})
    client.post("/api/tasks", json={"title": "T3", "status": "Em Progresso", "priority": "Crítica"})

    res = client.get("/api/dashboard")
    data = res.get_json()

    assert data["total_tasks"] == 3
    assert data["by_status"]["Concluído"] == 1
    assert data["by_status"]["Em Progresso"] == 1
    assert data["by_priority"]["Crítica"] == 2
    # Apenas a T3 é crítica e ainda não concluída (T2 é crítica mas já concluída)
    assert data["open_critical_tasks"] == 1
