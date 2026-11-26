
from flask import Flask

from config import Config


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    # Enregistrement des routes principales
    from app.routes.main import main_bp

    app.register_blueprint(main_bp)

    return app
