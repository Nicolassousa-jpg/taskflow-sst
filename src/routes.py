"""Rotas HTTP da aplicação TaskFlow (API + páginas)."""
from flask import Blueprint, jsonify, request, render_template

from src import db
from src.models import Task, STATUS_VALUES, PRIORITY_VALUES

bp = Blueprint("main", __name__)


@bp.route("/health")
def health():
    """Endpoint simples de verificação de disponibilidade (usado no CI)."""
    return jsonify(status="ok", service="taskflow"), 200


@bp.route("/")
def index():
    """Renderiza o quadro visual de tarefas."""
    return render_template("index.html", status_values=STATUS_VALUES)


# ---------------------------------------------------------------------------
# CRUD de Tarefas - API REST em JSON
# ---------------------------------------------------------------------------

@bp.route("/api/tasks", methods=["GET"])
def list_tasks():
    """Lista tarefas, com filtros opcionais por status e prioridade."""
    query = Task.query
    status = request.args.get("status")
    priority = request.args.get("priority")
    if status:
        query = query.filter_by(status=status)
    if priority:
        query = query.filter_by(priority=priority)
    tasks = query.order_by(Task.created_at.desc()).all()
    return jsonify([t.to_dict() for t in tasks]), 200


@bp.route("/api/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """Retorna uma tarefa específica pelo id."""
    task = db.session.get(Task, task_id)
    if not task:
        return jsonify(error="Tarefa não encontrada"), 404
    return jsonify(task.to_dict()), 200


@bp.route("/api/tasks", methods=["POST"])
def create_task():
    """Cria uma nova tarefa."""
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()

    if not title:
        return jsonify(error="O campo 'title' é obrigatório."), 400

    priority = data.get("priority", "Média")
    if priority not in PRIORITY_VALUES:
        return jsonify(error=f"Prioridade inválida. Use uma de: {PRIORITY_VALUES}"), 400

    status = data.get("status", "A Fazer")
    if status not in STATUS_VALUES:
        return jsonify(error=f"Status inválido. Use um de: {STATUS_VALUES}"), 400

    task = Task(
        title=title,
        description=data.get("description", ""),
        status=status,
        priority=priority,
        assigned_to=data.get("assigned_to"),
    )
    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()), 201


@bp.route("/api/tasks/<int:task_id>", methods=["PUT", "PATCH"])
def update_task(task_id):
    """Atualiza uma tarefa existente (ex.: mover entre colunas do Kanban)."""
    task = db.session.get(Task, task_id)
    if not task:
        return jsonify(error="Tarefa não encontrada"), 404

    data = request.get_json(silent=True) or {}

    if "title" in data:
        new_title = (data["title"] or "").strip()
        if not new_title:
            return jsonify(error="O campo 'title' não pode ficar vazio."), 400
        task.title = new_title

    if "description" in data:
        task.description = data["description"]

    if "status" in data:
        if data["status"] not in STATUS_VALUES:
            return jsonify(error=f"Status inválido. Use um de: {STATUS_VALUES}"), 400
        task.status = data["status"]

    if "priority" in data:
        if data["priority"] not in PRIORITY_VALUES:
            return jsonify(error=f"Prioridade inválida. Use uma de: {PRIORITY_VALUES}"), 400
        task.priority = data["priority"]

    if "assigned_to" in data:
        task.assigned_to = data["assigned_to"]

    db.session.commit()
    return jsonify(task.to_dict()), 200


@bp.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """Remove uma tarefa."""
    task = db.session.get(Task, task_id)
    if not task:
        return jsonify(error="Tarefa não encontrada"), 404

    db.session.delete(task)
    db.session.commit()
    return jsonify(message="Tarefa removida com sucesso."), 200


# ---------------------------------------------------------------------------
# Mudança de escopo: indicadores de desempenho da equipe
#
# Adicionado após o MVP inicial, a pedido do cliente (ver seção "Gestão de
# Mudanças" no README.md). Não altera o modelo de dados existente - apenas
# agrega os dados já armazenados nas tarefas.
# ---------------------------------------------------------------------------

@bp.route("/api/dashboard", methods=["GET"])
def dashboard():
    """Retorna indicadores agregados de desempenho da equipe."""
    all_tasks = Task.query.all()

    by_status = {status: 0 for status in STATUS_VALUES}
    by_priority = {priority: 0 for priority in PRIORITY_VALUES}

    for task in all_tasks:
        by_status[task.status] = by_status.get(task.status, 0) + 1
        by_priority[task.priority] = by_priority.get(task.priority, 0) + 1

    open_critical = sum(
        1 for t in all_tasks if t.priority == "Crítica" and t.status != "Concluído"
    )

    return jsonify(
        total_tasks=len(all_tasks),
        by_status=by_status,
        by_priority=by_priority,
        open_critical_tasks=open_critical,
    ), 200
