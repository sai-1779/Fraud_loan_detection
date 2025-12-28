from flask import Flask
from config import Config
from database import db

# Blueprints
from blueprints.auth import auth_bp
from blueprints.url_check import url_bp
from blueprints.kyc import kyc_bp
from blueprints.credit import credit_bp
from blueprints.device_monitor import device_bp
from blueprints.risk_aggregator import risk_bp
from blueprints.admin import admin_bp
from blueprints.forgery import forgery_bp
from blueprints.face import face_bp
from blueprints.liveness import liveness_bp
from flask import render_template, request, jsonify
from flask import redirect, url_for



def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize DB
    db.init_app(app)

    with app.app_context():
        db.create_all()

    # =========================
    # Register Blueprints
    # =========================
    app.register_blueprint(auth_bp)
    app.register_blueprint(face_bp)
    app.register_blueprint(forgery_bp)
    app.register_blueprint(url_bp)
    app.register_blueprint(kyc_bp)
    app.register_blueprint(credit_bp)
    app.register_blueprint(device_bp)     # ✅ FIXED
    app.register_blueprint(risk_bp)
    app.register_blueprint(liveness_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")

    # =========================
    # Health Check
    # =========================
    @app.route("/")
    def home():
        return redirect(url_for("auth.login"))

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
