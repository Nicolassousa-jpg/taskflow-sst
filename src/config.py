"""Configurações da aplicação TaskFlow."""
import os

BASE_DIR = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))


class Config:
    """Configuração base."""
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-troque-em-producao")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{os.path.join(BASE_DIR, 'taskflow.db')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Credenciais do usuário supervisor (login simples, para fins didáticos).
    ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "supervisor")
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "logistica123")


class TestConfig(Config):
    """Configuração usada nos testes automatizados (banco em memória)."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = False
