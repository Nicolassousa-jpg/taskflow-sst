"""Rotas HTTP da aplicação TaskFlow."""
from flask import Blueprint, jsonify

bp = Blueprint("main", __name__)


@bp.route("/health")
def health():
    """Endpoint simples de verificação de disponibilidade (usado no CI)."""
    return jsonify(status="ok", service="taskflow"), 200
