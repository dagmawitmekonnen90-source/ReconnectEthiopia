from flask import Flask
from flask_cors import CORS
import os

from .extensions import db, migrate, bcrypt, jwt


def create_app():

    app = Flask(__name__)

    # ============================================================
    # LOAD CONFIGURATION
    # ============================================================

    app.config.from_object("app.config.Config")


    # ============================================================
    # ENABLE CORS
    # ============================================================

    extra_origins = [
        o.strip()
        for o in os.getenv("FRONTEND_ORIGINS", "").split(",")
        if o.strip()
    ]

    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": [
                    "http://localhost:5173",
                    "http://127.0.0.1:5173",
                    "https://reconnect-ethiopia-1dza-ashen.vercel.app",
                ] + extra_origins,
                "supports_credentials": True,
            }
        },
        supports_credentials=True,
    )


    # ============================================================
    # INITIALIZE EXTENSIONS
    # ============================================================

    db.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)
    jwt.init_app(app)


    # ============================================================
    # IMPORT MODELS
    # ============================================================

    # Import models so Flask-Migrate can detect them
    from .models import User, MissingPerson, Sighting, CaseEvent, Notification, Institution, UnidentifiedRecord


    # ============================================================
    # REGISTER API ROUTES
    # ============================================================

    # Authentication routes
    from .routes.auth import auth_bp
    app.register_blueprint(auth_bp)


    # Missing person routes
    from .routes.missing_person import missing_person_bp
    app.register_blueprint(missing_person_bp)


    # Sighting routes
    from .routes.sighting import sighting_bp
    app.register_blueprint(sighting_bp)


    # Case event / timeline routes
    from .routes.case_event import case_event_bp
    app.register_blueprint(case_event_bp)


    # Admin routes
    from .routes.admin import admin_bp
    app.register_blueprint(admin_bp)

    # Dashboard reports routes
    from .routes.dashboard_reports import dashboard_reports_bp
    app.register_blueprint(dashboard_reports_bp)

    # Institution + unidentified records routes
    from .routes.institution import institution_bp
    app.register_blueprint(institution_bp)

    # Notification routes
    from .routes.notification import notification_bp
    app.register_blueprint(notification_bp)


    @app.route("/")
    def home():
        return {
            "name": "ReConnect Ethiopia API",
            "status": "ok",
            "health": "/health"
        }, 200


    # ============================================================
    # HEALTH CHECK
    # ============================================================

    @app.route("/health")
    def health():
        return {
            "status": "ok",
            "message": "ReConnect Ethiopia backend is running"
        }, 200


    # ============================================================
    # RETURN APP
    # ============================================================

    return app