import os
from flask import Flask
from .config import get_config_class
from .extensions import db, migrate, login_manager, mail


def create_app() -> Flask:
    app = Flask(__name__, instance_relative_config=True, static_folder=None)

    # Ensure instance folder exists
    os.makedirs(app.instance_path, exist_ok=True)

    # Load configuration
    config_name = os.getenv("FLASK_ENV", "development").lower()
    app.config.from_object(get_config_class(config_name))

    # Init extensions
    db.init_app(app)
    migrate.init_app(app, db)
    mail.init_app(app)

    login_manager.init_app(app)
    login_manager.login_view = "admin.login"

    @login_manager.user_loader
    def load_user(user_id: str):
        # Lazy import to avoid circulars
        from .admin.auth import get_admin_user_by_id
        return get_admin_user_by_id(user_id)

    # Register blueprints
    from .public.routes import public_bp
    from .admin.routes import admin_bp

    app.register_blueprint(public_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")

    # Create tables on first run if using SQLite fallback
    with app.app_context():
        try:
            from . import models  # noqa: F401 - ensure models are imported
            db.create_all()
        except Exception:
            # In production use migrations; ignore create_all errors here
            pass

    # Simple health endpoint
    @app.get("/healthz")
    def healthz():
        return {"status": "ok"}

    return app
