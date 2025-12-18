from flask import Flask
from config import Config
from database import db
from blueprints.auth import auth_bp
from blueprints.url_check import url_bp
from blueprints.kyc import kyc_bp
from blueprints.face_verif import face_bp
from blueprints.credit import credit_bp
from blueprints.forgery import forgery_bp
from blueprints.device_monitor import device_bp
from blueprints.risk_aggregator import risk_bp
from blueprints.admin import admin_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    with app.app_context():
        db.create_all()

    app.register_blueprint(auth_bp)
    app.register_blueprint(url_bp)
    app.register_blueprint(kyc_bp)
    app.register_blueprint(face_bp)
    app.register_blueprint(credit_bp)
    app.register_blueprint(forgery_bp)
    app.register_blueprint(device_bp)
    app.register_blueprint(risk_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')

    return app

if __name__ == "__main__":
    create_app().run(debug=True)
