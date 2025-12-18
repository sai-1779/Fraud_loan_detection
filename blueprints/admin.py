from flask import Blueprint, render_template
from models import FraudAlert, User, URLCheck, DeviceLog

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/')
def admin_home():
    alerts = FraudAlert.query.order_by(FraudAlert.created_on.desc()).limit(50).all()
    users = User.query.count()
    url_checks = URLCheck.query.count()
    devices = DeviceLog.query.count()
    return render_template('admin_dashboard.html', alerts=alerts, users=users, url_checks=url_checks, devices=devices)
