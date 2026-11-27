
from flask import Flask

from config import Config
from app.extensions import db, migrate


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    # Import des modèles pour que Flask-Migrate les détecte
    from app.models import Dish

    # Initialisation de la base de données
    db.init_app(app)

    # Initialisation des migrations
    migrate.init_app(app, db)

    # Enregistrement des routes principales
    from app.routes.main import main_bp

    app.register_blueprint(main_bp)

    # Enregistrement des routes des plats
    from app.routes.dishes import dishes_bp

    app.register_blueprint(dishes_bp)

    return app
