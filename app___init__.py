# app/__init__.py
# Create the Flask app using the application factory pattern.
import os
from flask import Flask
from .config import Config
from .extensions import db, login_manager, migrate
from .auth import auth_bp
from .main import main_bp

def create_app(test_config=None):
    """Application factory: create and configure the app."""
    app = Flask(__name__, static_folder='static', template_folder='templates')

    # Load default config
    app.config.from_object(Config)

    # Load environment config if present
    if test_config:
        app.config.update(test_config)
    else:
        # override from environment variables if provided
        app.config.from_envvar('APP_CONFIG_FILE', silent=True)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)

    # Create upload folder if it doesn't exist
    upload_folder = app.config.get("UPLOAD_FOLDER")
    if upload_folder:
        os.makedirs(upload_folder, exist_ok=True)

    return app