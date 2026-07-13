"""TaskFlow — pacote principal da aplicação.

Usa o padrão Application Factory para permitir configurações distintas
em desenvolvimento, producao e testes automatizados (ver src/config.py).
"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def create_app(config_class="src.config.Config"):
    """Cria e configura uma instância da aplicação Flask."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    from src.routes import bp as main_bp
    app.register_blueprint(main_bp)

    with app.app_context():
        db.create_all()

    return app
