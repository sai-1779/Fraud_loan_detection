from flask import Blueprint, request, session, current_app
from models import DeviceLog
from database import db
from utils.device_utils import fingerprint_from_request
import datetime

device_bp = Blueprint('device', __name__)

@device_bp.before_app_request
def log_device():
    from flask import request
    if 'user_id' not in session:
        return
    ip = request.remote_addr
    ua = request.headers.get('User-Agent')
    fp = fingerprint_from_request(request)
    rec = DeviceLog(user_id=session['user_id'], ip=ip, user_agent=ua, fingerprint=fp)
    db.session.add(rec)
    db.session.commit()
