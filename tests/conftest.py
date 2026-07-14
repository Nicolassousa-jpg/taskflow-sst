"""Fixtures compartilhadas dos testes automatizados do TaskFlow."""
import pytest

from src import create_app, db as _db


@pytest.fixture()
def app():
    """Cria uma instância da aplicação configurada para testes (SQLite em memória)."""
    app = create_app("src.config.TestConfig")
    yield app
    with app.app_context():
        _db.session.remove()
        _db.drop_all()


@pytest.fixture()
def client(app):
    """Cliente de testes HTTP do Flask."""
    return app.test_client()
