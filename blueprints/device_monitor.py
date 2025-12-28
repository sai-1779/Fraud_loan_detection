from flask import Blueprint, request, session
from models import DeviceLog

device_bp = Blueprint("device_bp", __name__)

@device_bp.before_request
def log_device():
    ip = request.remote_addr
    ua = request.headers.get("User-Agent")
    fp = request.headers.get("X-Device-Fingerprint", "unknown")

    rec = DeviceLog(
        user_id=session.get("user_id"),
        ip=ip,
        user_agent=ua,
        fingerprint=fp
    )

    print("Device Logged:", rec.__dict__)
