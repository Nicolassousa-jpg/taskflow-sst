"""Modelos de dados da aplicação TaskFlow."""
from datetime import datetime

from src import db

STATUS_VALUES = ("A Fazer", "Em Progresso", "Concluído")
PRIORITY_VALUES = ("Baixa", "Média", "Alta", "Crítica")


class Task(db.Model):
    """Representa uma tarefa dentro do fluxo de trabalho da equipe."""

    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(140), nullable=False)
    description = db.Column(db.Text, nullable=True, default="")
    status = db.Column(db.String(20), nullable=False, default="A Fazer")
    priority = db.Column(db.String(10), nullable=False, default="Média")
    assigned_to = db.Column(db.String(80), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def to_dict(self):
        """Serializa a tarefa para um dicionário (usado pela API JSON)."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "priority": self.priority,
            "assigned_to": self.assigned_to,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    def __repr__(self):
        return f"<Task {self.id} '{self.title}' ({self.status}/{self.priority})>"
